#!/usr/bin/env python3
"""Décline les sprites de joueur en tenues de la garde-robe (recoloration, sans dépendance).

    python3 scripts/generer-tenues.py

Lit  alcazan-front-prod/public/img/classes/<classe>_<sexe>.png (32 × 32, RGBA 8 bits)
Écrit alcazan-front-prod/public/img/classes/<classe>_<sexe>_<tenue>.png

Le suffixe est la colonne `cosmetique.valeur` d'une tenue. Rejouable : les sprites d'origine ne
sont jamais modifiés. Seul le vêtement change ; la peau, les yeux, le contour et les armes
gardent leurs couleurs. Une tenue doit exister pour TOUTES les classes et les deux sexes : le
client ne sait pas se replier, une image manquante rendrait le joueur invisible.
"""
import colorsys
import os
import struct
import zlib

DOSSIER = os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'alcazan-front-prod', 'public', 'img', 'classes')
CLASSES = ('gueux', 'guerrier', 'archer', 'sorcier', 'moine')
SEXES = ('feminin', 'masculin')

# Par matière : rampe du sombre au clair. `None` = matière laissée telle quelle.
TENUES = {
    'givre': {
        'etoffe': ('#0c2a47', '#2b78b5', '#9adcff'),
        'parure': ('#4d6072', '#a9c3d4', '#f4fbff'),
        'lin': ('#3f5f78', '#a5cfe4', '#eaf8ff'),
        'blanc': ('#587388', '#b9d8e8', '#f2fbff'),
    },
    'braise': {
        'etoffe': ('#2a0509', '#9e1626', '#ff5a36'),
        'parure': ('#7a4200', '#f0a81c', '#ffe27a'),
        'lin': ('#241d22', '#54434c', '#93808a'),
        'blanc': ('#2b2429', '#655761', '#b3a3ad'),
    },
    'nuit': {
        'etoffe': ('#150b33', '#5636a6', '#b48cff'),
        'parure': ('#0a4a50', '#22b3ad', '#7ff5e0'),
        'lin': ('#23253c', '#5a5f8c', '#a3a9d6'),
        'blanc': ('#32355a', '#7d83b8', '#cfd4f5'),
    },
    # Reliques : la Larme de l'Aube et le Cœur de l'écorce ancienne.
    'aube': {
        'etoffe': ('#4a1f3f', '#d9737a', '#ffc9a3'),
        'parure': ('#8a5a14', '#f2c04d', '#fff0b0'),
        'lin': ('#6d4a4a', '#e0b8a8', '#fff2e2'),
        'blanc': ('#8a6d68', '#f0d8c8', '#fffaf0'),
    },
    'ecorce': {
        'etoffe': ('#12240f', '#3f6b2c', '#9cc05a'),
        'parure': ('#4a3314', '#a8834a', '#e8cf98'),
        'lin': ('#2b2416', '#6b5a38', '#b3a071'),
        'blanc': ('#33301c', '#77744a', '#c4c692'),
    },
}


def lire(chemin):
    donnees = open(chemin, 'rb').read()
    i, idat = 8, b''
    while i < len(donnees):
        taille, nature = struct.unpack('>I4s', donnees[i:i + 8])
        corps = donnees[i + 8:i + 8 + taille]
        i += 12 + taille
        if nature == b'IHDR':
            largeur, hauteur, bits, couleur, _, _, entrelace = struct.unpack('>IIBBBBB', corps)
            if (bits, couleur, entrelace) != (8, 6, 0):
                raise ValueError('RGBA 8 bits non entrelacé attendu : ' + chemin)
        elif nature == b'IDAT':
            idat += corps
    brut = zlib.decompress(idat)
    pas, precedente, pixels, k = largeur * 4, bytearray(largeur * 4), [], 0
    for _ in range(hauteur):
        filtre, ligne = brut[k], bytearray(brut[k + 1:k + 1 + pas])
        k += 1 + pas
        for x in range(pas):
            gauche = ligne[x - 4] if x >= 4 else 0
            haut = precedente[x]
            coin = precedente[x - 4] if x >= 4 else 0
            if filtre == 1:
                ajout = gauche
            elif filtre == 2:
                ajout = haut
            elif filtre == 3:
                ajout = (gauche + haut) // 2
            elif filtre == 4:
                p = gauche + haut - coin
                da, dh, dc = abs(p - gauche), abs(p - haut), abs(p - coin)
                ajout = gauche if da <= dh and da <= dc else (haut if dh <= dc else coin)
            else:
                ajout = 0
            ligne[x] = (ligne[x] + ajout) & 255
        pixels.append([tuple(ligne[j:j + 4]) for j in range(0, pas, 4)])
        precedente = ligne
    return pixels


def ecrire(chemin, pixels):
    brut = b''.join(b'\0' + b''.join(bytes(p) for p in ligne) for ligne in pixels)

    def bloc(nature, corps):
        return struct.pack('>I', len(corps)) + nature + corps + struct.pack('>I', zlib.crc32(nature + corps) & 0xffffffff)

    with open(chemin, 'wb') as fichier:
        fichier.write(b'\x89PNG\r\n\x1a\n'
                      + bloc(b'IHDR', struct.pack('>IIBBBBB', len(pixels[0]), len(pixels), 8, 6, 0, 0, 0))
                      + bloc(b'IDAT', zlib.compress(brut, 9)) + bloc(b'IEND', b''))


def matiere(rouge, vert, bleu):
    """Ce que représente une couleur du jeu de sprites ; None = ne pas toucher."""
    teinte, saturation, valeur = colorsys.rgb_to_hsv(rouge / 255, vert / 255, bleu / 255)
    teinte *= 360
    if valeur < 0.14:
        return None                                   # contour
    if saturation < 0.1:
        return 'blanc' if valeur > 0.62 else None     # tissu blanc / métal sombre et armes
    if not 8 <= teinte <= 66:
        return None                                   # yeux
    if saturation >= 0.62:
        return 'parure' if teinte >= 32 and valeur > 0.35 else 'etoffe'
    if saturation <= 0.31 and teinte < 46:
        return 'lin'                                  # étoffes écrues
    return None                                       # peau, barbe, bois


def recolorer(pixel, tenue):
    rouge, vert, bleu, alpha = pixel
    nature = matiere(rouge, vert, bleu) if alpha else None
    if nature is None:
        return pixel
    rampe = [tuple(int(c[i:i + 2], 16) for i in (1, 3, 5)) for c in tenue[nature]]
    t = max(rouge, vert, bleu) / 255
    bas, haut, u = (rampe[0], rampe[1], t / 0.6) if t < 0.6 else (rampe[1], rampe[2], (t - 0.6) / 0.4)
    return tuple(round(bas[i] + (haut[i] - bas[i]) * u) for i in range(3)) + (alpha,)


def main():
    total = 0
    for classe in CLASSES:
        for sexe in SEXES:
            pixels = lire(os.path.join(DOSSIER, f'{classe}_{sexe}.png'))
            for nom, tenue in TENUES.items():
                ecrire(os.path.join(DOSSIER, f'{classe}_{sexe}_{nom}.png'),
                       [[recolorer(p, tenue) for p in ligne] for ligne in pixels])
                total += 1
    print(f'{total} sprites écrits.')


if __name__ == '__main__':
    main()
