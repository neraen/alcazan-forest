"""Lecture/écriture PNG en Python pur (8 bits, RGB ou RGBA, non entrelacé) et manipulation
d'images comme listes de lignes de tuples (r, g, b, a). Aucune dépendance."""
import struct
import zlib

VIDE = (0, 0, 0, 0)


def lire(chemin):
    donnees = open(chemin, 'rb').read()
    i, idat, palette, transparence = 8, b'', [], b''
    while i < len(donnees):
        taille, nature = struct.unpack('>I4s', donnees[i:i + 8])
        corps = donnees[i + 8:i + 8 + taille]
        i += 12 + taille
        if nature == b'IHDR':
            largeur, hauteur, bits, couleur, _, _, entrelace = struct.unpack('>IIBBBBB', corps)
            if bits != 8 or couleur not in (2, 3, 6) or entrelace:
                raise ValueError('RGB/RGBA/palette 8 bits non entrelacé attendu : ' + chemin)
        elif nature == b'PLTE':
            palette = [tuple(corps[j:j + 3]) for j in range(0, len(corps), 3)]
        elif nature == b'tRNS':
            transparence = corps
        elif nature == b'IDAT':
            idat += corps
    octets = {6: 4, 2: 3, 3: 1}[couleur]
    brut = zlib.decompress(idat)
    pas, precedente, lignes, k = largeur * octets, bytearray(largeur * octets), [], 0
    for _ in range(hauteur):
        filtre, ligne = brut[k], bytearray(brut[k + 1:k + 1 + pas])
        k += 1 + pas
        if filtre == 1:
            for x in range(octets, pas):
                ligne[x] = (ligne[x] + ligne[x - octets]) & 255
        elif filtre == 2:
            for x in range(pas):
                ligne[x] = (ligne[x] + precedente[x]) & 255
        elif filtre == 3:
            for x in range(pas):
                gauche = ligne[x - octets] if x >= octets else 0
                ligne[x] = (ligne[x] + (gauche + precedente[x]) // 2) & 255
        elif filtre == 4:
            for x in range(pas):
                gauche = ligne[x - octets] if x >= octets else 0
                haut = precedente[x]
                coin = precedente[x - octets] if x >= octets else 0
                p = gauche + haut - coin
                da, dh, dc = abs(p - gauche), abs(p - haut), abs(p - coin)
                ligne[x] = (ligne[x] + (gauche if da <= dh and da <= dc else (haut if dh <= dc else coin))) & 255
        lignes.append(ligne)
        precedente = ligne
    if couleur == 3:
        couleurs = [palette[j] + ((transparence[j],) if j < len(transparence) else (255,)) for j in range(len(palette))]
        return [[couleurs[o] for o in l] for l in lignes]
    if octets == 3:
        return [[(l[j], l[j + 1], l[j + 2], 255) for j in range(0, pas, 3)] for l in lignes]
    return [[tuple(l[j:j + 4]) for j in range(0, pas, 4)] for l in lignes]


def ecrire(chemin, pixels):
    brut = b''.join(b'\0' + b''.join(bytes(p) for p in ligne) for ligne in pixels)

    def bloc(nature, corps):
        return struct.pack('>I', len(corps)) + nature + corps + struct.pack('>I', zlib.crc32(nature + corps) & 0xffffffff)

    with open(chemin, 'wb') as fichier:
        fichier.write(b'\x89PNG\r\n\x1a\n'
                      + bloc(b'IHDR', struct.pack('>IIBBBBB', len(pixels[0]), len(pixels), 8, 6, 0, 0, 0))
                      + bloc(b'IDAT', zlib.compress(brut, 9)) + bloc(b'IEND', b''))


def vide(largeur, hauteur):
    return [[VIDE] * largeur for _ in range(hauteur)]


def decouper(image, x, y, largeur, hauteur):
    return [ligne[x:x + largeur] for ligne in image[y:y + hauteur]]


def miroir(image):
    return [list(reversed(ligne)) for ligne in image]


def coller(fond, motif, x, y):
    """Compose `motif` sur `fond` (alpha « over »), en place."""
    for j, ligne in enumerate(motif):
        cible = fond[y + j]
        for i, (r, g, b, a) in enumerate(ligne):
            if a == 0:
                continue
            if a == 255:
                cible[x + i] = (r, g, b, 255)
                continue
            r0, g0, b0, a0 = cible[x + i]
            af = a / 255
            ao = af + (a0 / 255) * (1 - af)
            if ao == 0:
                continue
            mel = lambda c, c0: round((c * af + c0 * (a0 / 255) * (1 - af)) / ao)
            cible[x + i] = (mel(r, r0), mel(g, g0), mel(b, b0), round(ao * 255))
    return fond


def transformer(image, fonction):
    return [[fonction(p) for p in ligne] for ligne in image]
