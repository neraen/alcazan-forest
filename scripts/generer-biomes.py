#!/usr/bin/env python3
"""Génère les tilesets de BIOMES (désert, volcan, forêt profonde, marais) — sans dépendance.

    python3 scripts/generer-biomes.py            # tous les biomes
    python3 scripts/generer-biomes.py desert     # un seul

Pour chaque biome, dans alcazan-back-prod/assets/tilesets/ :
- `<planche>-<biome>.png` : les planches A1 → C d'« Extérieur » RECOLORÉES par matière
  (`biomes/couleurs.py`). Les tuiles restent aux mêmes places : les passages du tileset source
  restent vrais, et une carte peinte en « Extérieur » change d'ambiance en changeant de tileset.
- `Biome_<biome>_E.png` + `.passages.json` : la planche d'OBJETS propre au biome (emplacement E),
  composée d'objets repris des planches du jeu et recolorés (maisons jaunies, ruines de grès,
  arbres calcinés…) et d'objets dessinés par code (`biomes/dessin.py` : cactus, rochers,
  cheminées volcaniques, fissures de lave, roseaux…). Les passages de chaque
  tuile sont écrits à côté (bas d'objet bloquant, haut « étoile », objets au sol traversables).

Ensuite : `docker exec symfony-backend php bin/console app:tileset:deriver 2 <id> "<nom>" <biome>
--planche E=Biome_<biome>_E`, puis `./scripts/content-dump.sh`. Doc §48.
"""
import inspect
import json
import os
import sys

sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), 'biomes'))

from catalogue import BIOMES  # noqa: E402
from couleurs import recoloreur  # noqa: E402
from png import coller, decouper, ecrire, lire, miroir, transformer, vide  # noqa: E402

DOSSIER = os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'alcazan-back-prod', 'assets', 'tilesets')
TUILE = 48

# Planches recolorées : emplacements A1 → C du tileset « Extérieur ». Celles de BÂTIMENTS
# reçoivent les règles `bati` (un bleu n'y est jamais de l'eau mais un toit).
PLANCHES = ('Outside_A1', 'Outside_A2', 'Outside_A3', 'Outside_A4', 'Outside_A5', 'Outside_B', 'Outside_C')
PLANCHES_BATI = ('Outside_A3', 'Outside_A4', 'Outside_C')

ETOILE, BLOQUE = 0x10, 0x0f

_sources = {}


def source(nom):
    if nom not in _sources:
        _sources[nom] = lire(os.path.join(DOSSIER, nom + '.png'))
    return _sources[nom]


def image_objet(objet):
    largeur, hauteur = objet['largeur'] * TUILE, objet['hauteur'] * TUILE
    if objet['type'] == 'dessin':
        fonction = objet['fonction']
        kwargs = dict(objet['kwargs'])
        if 'largeur' in inspect.signature(fonction).parameters:
            kwargs.update(largeur=largeur, hauteur=hauteur)
        image = fonction(*objet['args'], **kwargs)
    else:
        image = [list(ligne) for ligne in decouper(source(objet['planche']), objet['col'] * TUILE,
                                                   objet['ligne'] * TUILE, largeur, hauteur)]
        for (x, y, l, h) in objet['effacer']:
            for j in range(y, min(y + h, hauteur)):
                for i in range(x, min(x + l, largeur)):
                    image[j][i] = (0, 0, 0, 0)
        if objet['regles']:
            image = transformer(image, recoloreur(objet['regles']))
        if objet['miroir']:
            image = miroir(image)
    if len(image) != hauteur or len(image[0]) != largeur:
        raise ValueError(f"Objet de {len(image[0])}×{len(image)} px annoncé {largeur}×{hauteur}")
    return image


def composer(objets):
    """Range les objets dans une planche 16 × 16 tuiles, moitié gauche puis droite (une moitié =
    une colonne de 8 tuiles dans la palette de RPG Maker : un objet ne la chevauche jamais)."""
    planche = vide(16 * TUILE, 16 * TUILE)
    occupe = [[False] * 16 for _ in range(16)]
    passages, inventaire = [0] * 256, []
    for objet in objets:
        l, h = objet['largeur'], objet['hauteur']
        place = next(((c, r) for moitie in (0, 8) for r in range(16 - h + 1) for c in range(moitie, moitie + 8 - l + 1)
                      if not any(occupe[r + j][c + i] for j in range(h) for i in range(l))), None)
        if place is None:
            raise ValueError('Planche d\'objets pleine')
        c, r = place
        coller(planche, image_objet(objet), c * TUILE, r * TUILE)
        inventaire.append({'cle': cle(objet), 'col': c, 'ligne': r, 'largeur': l, 'hauteur': h})
        for j in range(h):
            for i in range(l):
                occupe[r + j][c + i] = True
                col, ligne = c + i, r + j
                index = (128 if col >= 8 else 0) + ligne * 8 + col % 8
                passages[index] = 0 if not objet['bloque'] else (BLOQUE if j == h - 1 else ETOILE)
    return planche, passages, inventaire


def cle(objet):
    """Nom stable d'un objet de la planche (sert aux scènes d'essai et à s'y retrouver)."""
    if objet['type'] == 'dessin':
        return objet['fonction'].__name__ + ':' + ','.join(str(a) for a in objet['args'])
    return f"{objet['planche']}:{objet['col']},{objet['ligne']}" + (':miroir' if objet['miroir'] else '')


def generer(biome):
    definition = BIOMES[biome]
    for planche in PLANCHES:
        regles = definition['bati'] if planche in PLANCHES_BATI else definition['regles']
        ecrire(os.path.join(DOSSIER, f'{planche}-{biome}.png'), transformer(source(planche), recoloreur(regles)))
    planche, passages, inventaire = composer(definition['objets']())
    nom = f'Biome_{biome}_E'
    ecrire(os.path.join(DOSSIER, nom + '.png'), planche)
    with open(os.path.join(DOSSIER, nom + '.passages.json'), 'w') as fichier:
        json.dump(passages, fichier)
    with open(os.path.join(DOSSIER, nom + '.objets.json'), 'w') as fichier:
        fichier.write('[\n' + ',\n'.join(json.dumps(o, ensure_ascii=False) for o in inventaire) + '\n]\n')
    print(f'{biome} : 7 planches recolorées + {nom}.png ({sum(1 for p in passages if p)} tuiles bloquantes)')


def main():
    biomes = sys.argv[1:] or list(BIOMES)
    inconnus = [b for b in biomes if b not in BIOMES]
    if inconnus:
        sys.exit('Biome inconnu : ' + ', '.join(inconnus) + ' (connus : ' + ', '.join(BIOMES) + ')')
    for biome in biomes:
        generer(biome)


if __name__ == '__main__':
    main()
