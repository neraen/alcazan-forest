"""Les biomes : recoloration des planches d'« Extérieur » (A1 → C, tuiles aux mêmes places) et
planche d'OBJETS propre au biome (emplacement E), composée d'objets repris des planches du jeu
(recolorés) et d'objets dessinés par `dessin.py`.

Une entrée d'objet : `copie(planche, col, ligne, largeur, hauteur, regles)` ou `dessin(...)`,
en TUILES de 48 px. `bloque` décide des passages : la rangée du bas bloque (0x0f), les rangées
supérieures sont « étoile » (0x10, bloquante elle aussi dans ce jeu, cf. doc §45.3) ; un objet
au sol (fissure, rides, ossements) est traversable (0).
"""
from couleurs import vers


# --- Règles de recoloration (matière → (t, s, v) → (t, s, v)) ---------------------------------

def lave(clarte):
    """Rampe de la lave : rouge sombre (creux) → orange → jaune pâle (reflets devenus veines)."""
    return 4 + 48 * clarte ** 1.4, 1 - 0.4 * clarte ** 3, 0.42 + 0.58 * clarte


def _borne(x):
    return 0.0 if x < 0 else (1.0 if x > 1 else x)


DESERT = {
    'vert': lambda t, s, v: (vers(t, 46, 0.9), s * 0.55, v * 0.98),
    'sable': lambda t, s, v: (t - 4, s * 1.15, v),
    'neige': lambda t, s, v: (38, 0.20 + (1 - v) * 0.4, v * 0.96),
    'eau': lambda t, s, v: (t - 10, s, v),
    'pierre': lambda t, s, v: (40, 0.16 + s, min(1.0, v * 1.03)),
    'poison': lambda t, s, v: (vers(t, 30, 0.85), s * 0.6, v),
}

# Toitures bleues et tour violette des planches de bâtiments : du bleu n'y est jamais de l'eau.
DESERT_BATI = {**DESERT,
               'eau': lambda t, s, v: (22, s * 0.6 + 0.12, min(1.0, v * 1.1)),
               'poison': lambda t, s, v: (30, s * 0.55, v * 1.05)}

VOLCAN = {
    'vert': lambda t, s, v: (10, s * 0.32, v * 0.42),
    'sable': lambda t, s, v: (22, 0.16, v * 0.40),
    'bois': lambda t, s, v: (t, s * 0.55, v * 0.55),
    'pierre': lambda t, s, v: (15, max(s, 0.06), v * 0.50),
    'neige': lambda t, s, v: (20, 0.05, v * 0.62),
    'eau': lambda t, s, v: lave(_borne((v - 0.12) / 0.50)),
    'poison': lambda t, s, v: (352, s, v * 0.85),
    'autre': lambda t, s, v: (t, s * 0.8, v * 0.7),
}

VOLCAN_BATI = {**VOLCAN, 'eau': lambda t, s, v: (350, s * 0.5, v * 0.55)}

FORET = {
    'vert': lambda t, s, v: (vers(t, 148, 0.6), s * 0.82, v * 0.50),
    'sable': lambda t, s, v: (30, max(s * 1.1, 0.38), v * 0.50),
    'eau': lambda t, s, v: (t - 15, s, v * 0.70),
    'neige': lambda t, s, v: (t, s, v * 0.75),
    'bois': lambda t, s, v: (t, s, v * 0.78),
    'pierre': lambda t, s, v: (150, max(s, 0.05), v * 0.75),
    'poison': lambda t, s, v: (t, s, v * 0.75),
    'autre': lambda t, s, v: (t, s, v * 0.8),
}

MARAIS = {
    'vert': lambda t, s, v: (vers(t, 78, 0.7), s * 0.62, v * 0.62),
    'eau': lambda t, s, v: (vers(t, 85, 0.8), s * 0.5 + 0.1, v * 0.62),
    'sable': lambda t, s, v: (30, s * 0.6, v * 0.45),
    'bois': lambda t, s, v: (t, s * 0.8, v * 0.7),
    'pierre': lambda t, s, v: (85, max(s, 0.06), v * 0.68),
    'neige': lambda t, s, v: (80, 0.12, v * 0.6),
    'poison': lambda t, s, v: (100, s * 0.8, v * 0.7),
    'autre': lambda t, s, v: (t, s * 0.85, v * 0.75),
}

MARAIS_BATI = {**MARAIS, 'eau': lambda t, s, v: (90, s * 0.35, v * 0.6)}

# Objets particuliers
MAISON_DESERT = {
    'eau': lambda t, s, v: (17, 0.62, 0.30 + v * 0.80),                      # toit de tuiles cuites
    'sable': lambda t, s, v: (43, s * 0.7, min(1.0, v * 1.15)),               # crépi ocre jauni
    'bois': lambda t, s, v: (26, s * 0.75, v * 0.92),
    'vert': lambda t, s, v: (vers(t, 70, 0.5), s * 0.75, v * 0.9),
    'pierre': lambda t, s, v: (40, 0.18 + s, min(1.0, v * 1.03)),
}

GRES = {  # le bronze des ruines « harpie » devient grès pâle, les gemmes turquoise
    'bois': lambda t, s, v: (38, s * 0.42, min(1.0, v * 1.08)),
    'sable': lambda t, s, v: (40, s * 0.45, min(1.0, v * 1.06)),
    'autre': lambda t, s, v: (36, s * 0.4, min(1.0, v * 1.05)),
    'vert': lambda t, s, v: (172, s * 0.9, v),
}

PIERRE_DE_GRES = {k: (lambda t, s, v: (40, 0.24, min(1.0, 0.12 + v * 1.0))) for k in ('pierre', 'neige', 'eau', 'autre')}

OBSIDIENNE = {k: (lambda t, s, v: (265, 0.22, v * 0.40)) for k in ('pierre', 'neige', 'autre')}

STATUE_VOLCAN = {
    'pierre': lambda t, s, v: (8, 0.20, v * 0.50),
    'neige': lambda t, s, v: (8, 0.20, v * 0.50),
    'autre': lambda t, s, v: (5, s, v * 0.6),
    'sable': lambda t, s, v: (22, 1.0, min(1.0, v * 1.1)),
    'bois': lambda t, s, v: (14, 1.0, min(1.0, v * 1.1)),
}

CRISTAL_ROUGE = {
    'vert': lambda t, s, v: (6, min(1.0, s * 1.1), v),
    'bois': lambda t, s, v: (16, s * 0.3, v * 0.45),
    'sable': lambda t, s, v: (16, s * 0.3, v * 0.45),
    'autre': lambda t, s, v: (16, s * 0.3, v * 0.45),
}

CALCINE = {
    'bois': lambda t, s, v: (18, s * 0.35, v * 0.40),
    'sable': lambda t, s, v: (18, s * 0.30, v * 0.45),
    'vert': lambda t, s, v: (18, s * 0.25, v * 0.40),
    'autre': lambda t, s, v: (18, s * 0.3, v * 0.4),
    'pierre': lambda t, s, v: (18, 0.08, v * 0.42),
    'neige': lambda t, s, v: (18, 0.08, v * 0.42),
}

BOIS_MORT_MARAIS = {
    'bois': lambda t, s, v: (72, 0.16, v * 0.62),
    'sable': lambda t, s, v: (72, 0.16, v * 0.62),
    'vert': lambda t, s, v: (82, s * 0.6, v * 0.6),
    'autre': lambda t, s, v: (72, 0.16, v * 0.6),
}


# --- Entrées du catalogue ---------------------------------------------------------------------

def copie(planche, col, ligne, largeur=1, hauteur=1, regles=None, bloque=True, effacer=(), miroir=False):
    return {'type': 'copie', 'planche': planche, 'col': col, 'ligne': ligne, 'largeur': largeur,
            'hauteur': hauteur, 'regles': regles, 'bloque': bloque, 'effacer': effacer, 'miroir': miroir}


def dessin(fonction, *args, l=1, h=1, bloque=True, **kwargs):  # noqa: E741
    """`l` × `h` tuiles ; une fonction qui accepte `largeur`/`hauteur` les reçoit en pixels."""
    return {'type': 'dessin', 'fonction': fonction, 'args': args, 'kwargs': kwargs,
            'largeur': l, 'hauteur': h, 'bloque': bloque}


def _desert():
    import dessin as d
    B, C, E, H = 'Outside_B', 'Outside_C', 'TileE-OutsideTown', 'harpy_B'
    # Maisons de la ville, recolorées en ocre ; les morceaux des maisons voisines sont effacés.
    maison1 = copie(E, 0, 0, 5, 5, MAISON_DESERT, effacer=[(0, 0, 48, 150), (206, 0, 34, 240), (192, 0, 14, 155)])
    maison2 = copie(E, 0, 5, 5, 5, MAISON_DESERT, effacer=[(0, 0, 35, 240), (35, 0, 13, 150), (206, 0, 34, 240), (192, 0, 14, 150)])
    return [
        # Moitié gauche : végétation et sol
        dessin(d.saguaro, 0, h=2), dessin(d.saguaro, 1, True, h=2), dessin(d.saguaro, 2, h=2),
        dessin(d.saguaro, 4, True, h=2),
        copie(B, 12, 5, 1, 2, DESERT), copie(B, 12, 5, 1, 2, DESERT, miroir=True), copie(B, 8, 5, 1, 2, DESERT),
        copie(B, 9, 5, 1, 2, DESERT),
        dessin(d.cactus_tonneau, 0), dessin(d.cactus_tonneau, 1), dessin(d.figuier_barbarie, 0),
        dessin(d.figuier_barbarie, 1), copie(B, 14, 5, regles=None), copie(B, 13, 5, regles=DESERT),
        copie(B, 15, 5, regles=DESERT, bloque=False), copie(B, 15, 6, regles=DESERT, bloque=False),
        copie(B, 11, 7, regles=DESERT, bloque=False), copie(B, 12, 7, regles=DESERT, bloque=False),
        dessin(d.rocher, 'gres', 0), dessin(d.rocher, 'gres', 1), dessin(d.rocher, 'gres', 3),
        dessin(d.rocher, 'gres', 6, 0.75), dessin(d.rocher, 'gres', 8, l=2, h=2),
        dessin(d.rocher, 'gres', 5, l=2, h=1),
        dessin(d.rides_de_sable, 0, bloque=False), dessin(d.rides_de_sable, 1, bloque=False),
        dessin(d.rides_de_sable, 2, bloque=False), dessin(d.rides_de_sable, 3, bloque=False),
        copie(C, 0, 3, bloque=False), copie(C, 1, 3, bloque=False), copie(C, 6, 3, regles=DESERT),
        copie(B, 3, 13, regles=DESERT, bloque=False), copie(B, 4, 9, regles=DESERT, bloque=False),
        # Moitié droite : bâti, ruines, campement
        maison1, maison2,
        copie(B, 8, 10, 3, 3, DESERT), copie(C, 6, 0, 1, 2, DESERT), copie(C, 6, 2, regles=DESERT),
        copie(C, 0, 0, 1, 2, PIERRE_DE_GRES), copie(C, 0, 2, regles=PIERRE_DE_GRES), copie(C, 1, 0, 1, 2, PIERRE_DE_GRES),
        copie(H, 2, 0, 3, 3, GRES), copie(H, 1, 0, 1, 3, GRES), copie(H, 0, 1, 1, 2, GRES),
        copie(H, 5, 6, 3, 1, GRES), copie(H, 5, 9, 1, 3, GRES), copie(H, 7, 9, 1, 3, GRES), copie(H, 3, 3, 1, 3, GRES),
        copie(H, 4, 3, 1, 3, GRES), copie(B, 3, 9, regles=DESERT), copie(B, 0, 10, regles=DESERT),
        copie(B, 5, 9, regles=DESERT), copie(B, 4, 10, regles=DESERT), copie(B, 1, 9, regles=DESERT),
        copie(B, 6, 9, regles=DESERT),
    ]


def _volcan():
    import dessin as d
    B, C, H = 'Outside_B', 'Outside_C', 'harpy_B'
    return [
        dessin(d.cheminee_volcanique, 0, h=2), dessin(d.cheminee_volcanique, 1, h=2),
        dessin(d.cheminee_volcanique, 2, h=2),
        copie(B, 8, 5, 1, 2, CALCINE), copie(B, 9, 5, 1, 2, CALCINE), copie(B, 8, 5, 1, 2, CALCINE, miroir=True),
        dessin(d.fissure_lave, 0, bloque=False), dessin(d.fissure_lave, 1, bloque=False),
        dessin(d.fissure_lave, 2, bloque=False), dessin(d.fissure_lave, 3, bloque=False),
        dessin(d.fissure_lave, 4, bloque=False), dessin(d.fissure_lave, 5, bloque=False),
        dessin(d.fissure_lave, 6, bloque=False), dessin(d.fissure_lave, 7, bloque=False),
        dessin(d.rocher, 'obsidienne', 0), dessin(d.rocher, 'obsidienne', 1), dessin(d.rocher, 'obsidienne', 2, 0.7),
        dessin(d.rocher, 'basalte', 3), dessin(d.rocher, 'basalte', 4), dessin(d.rocher, 'basalte', 5, 0.7),
        dessin(d.rocher, 'basalte', 6, l=2, h=2), dessin(d.rocher, 'obsidienne', 8, l=2, h=1),
        copie(C, 0, 3, regles=CALCINE, bloque=False), copie(C, 1, 3, bloque=False),
        copie(C, 2, 3, regles=CALCINE), copie(B, 11, 6, regles=CALCINE), copie(C, 5, 3, regles=CALCINE),
        copie(B, 4, 10, regles=VOLCAN), copie(B, 3, 13, regles=CALCINE, bloque=False),
        # Ruines d'obsidienne, statues, cristaux
        copie(C, 0, 0, 1, 2, OBSIDIENNE), copie(C, 1, 0, 1, 2, OBSIDIENNE), copie(C, 2, 0, 1, 2, OBSIDIENNE),
        copie(C, 0, 2, regles=OBSIDIENNE), copie(C, 1, 2, regles=OBSIDIENNE), copie(C, 2, 2, regles=OBSIDIENNE),
        copie(C, 5, 10, 2, 2, STATUE_VOLCAN), copie(C, 3, 10, 1, 2, STATUE_VOLCAN), copie(C, 0, 10, 1, 2, STATUE_VOLCAN),
        copie(C, 2, 6, 3, 2, STATUE_VOLCAN),
        copie(H, 2, 0, 3, 3, CRISTAL_ROUGE), copie(H, 1, 0, 1, 3, CRISTAL_ROUGE), copie(H, 0, 1, 1, 2, CRISTAL_ROUGE),
        copie(H, 5, 6, 3, 1, CRISTAL_ROUGE), copie(H, 5, 9, 1, 3, CRISTAL_ROUGE), copie(H, 7, 9, 1, 3, CRISTAL_ROUGE),
        copie(H, 4, 8, 1, 2, CRISTAL_ROUGE),
    ]


def _foret():
    import dessin as d
    B, C, W = 'Outside_B', 'Outside_C', 'W_Outside_C_mvt'
    return [
        copie(W, 0, 6, 3, 3, FORET), copie(B, 0, 14, 2, 2, FORET), copie(B, 2, 14, 2, 2, FORET),
        copie(B, 5, 11, 1, 2, FORET), copie(B, 6, 12, regles=FORET),
        copie(B, 10, 5, regles=FORET), copie(B, 11, 5, regles=FORET), copie(B, 10, 6, regles=FORET),
        dessin(d.lucioles, 0, bloque=False), dessin(d.lucioles, 1, bloque=False), dessin(d.lucioles, 2, bloque=False),
        dessin(d.lucioles, 3, '#9ff3ff', bloque=False),
        copie(B, 0, 11, regles=FORET, bloque=False), copie(B, 1, 11, regles=FORET, bloque=False),
        copie(B, 2, 11, regles=FORET, bloque=False), copie(B, 3, 11, regles=FORET, bloque=False),
        copie(B, 14, 6, regles=FORET, bloque=False), copie(B, 12, 7, regles=FORET, bloque=False),
        # Moitié droite : rochers moussus, ruines englouties, lianes
        dessin(d.rocher, 'roche_moussue', 0), dessin(d.rocher, 'roche_moussue', 1), dessin(d.rocher, 'roche_moussue', 3, 0.7),
        dessin(d.rocher, 'roche_moussue', 4, l=2, h=2), dessin(d.rocher, 'roche_moussue', 5, l=2, h=1),
        copie(C, 3, 0, 1, 2, FORET), copie(C, 3, 2, regles=FORET), copie(C, 3, 3, regles=FORET),
        copie(C, 5, 8, 3, 2, FORET), copie(C, 5, 0, 1, 2, FORET), copie(C, 5, 2, regles=FORET), copie(C, 5, 3, regles=FORET),
        copie(B, 8, 8, 1, 2, FORET), copie(B, 9, 8, 1, 2, FORET), copie(B, 10, 8, 1, 2, FORET), copie(B, 11, 8, 1, 2, FORET),
        copie(B, 4, 11, regles=FORET), copie(B, 4, 12, regles=FORET), copie(B, 11, 6, regles=FORET),
        copie(B, 7, 10, regles=FORET), copie(B, 9, 5, 1, 2, FORET),
    ]


def _marais():
    import dessin as d
    B, C = 'Outside_B', 'Outside_C'
    return [
        dessin(d.roseaux, 0), dessin(d.roseaux, 1), dessin(d.roseaux, 2, massettes=False), dessin(d.roseaux, 3),
        dessin(d.roseaux, 4, 96, h=2), dessin(d.roseaux, 5, 96, h=2), dessin(d.roseaux, 6, 96, False, h=2),
        copie(B, 8, 5, 1, 2, BOIS_MORT_MARAIS), copie(B, 9, 5, 1, 2, BOIS_MORT_MARAIS),
        copie(B, 8, 5, 1, 2, BOIS_MORT_MARAIS, miroir=True), copie(B, 9, 5, 1, 2, BOIS_MORT_MARAIS, miroir=True),
        copie(B, 13, 7, regles=MARAIS, bloque=False), copie(B, 14, 7, regles=MARAIS, bloque=False),
        copie(B, 15, 7, regles=MARAIS, bloque=False),
        dessin(d.bulles, 0, bloque=False), dessin(d.bulles, 1, bloque=False), dessin(d.bulles, 2, bloque=False),
        dessin(d.lucioles, 4, '#c8ff6a', bloque=False), dessin(d.lucioles, 5, '#c8ff6a', bloque=False),
        copie(B, 10, 5, regles=MARAIS), copie(B, 11, 6, regles=BOIS_MORT_MARAIS), copie(B, 4, 12, regles=BOIS_MORT_MARAIS),
        copie(C, 0, 3, regles=MARAIS, bloque=False), copie(C, 1, 3, regles=MARAIS, bloque=False),
        copie(B, 11, 7, regles=MARAIS, bloque=False), copie(B, 0, 11, regles=MARAIS, bloque=False),
        copie(B, 2, 11, regles=MARAIS, bloque=False),
        # Moitié droite : pontons, rochers, ruines noyées
        copie(B, 0, 2, 4, 2, MARAIS), copie(B, 4, 2, 4, 2, MARAIS),
        dessin(d.rocher, 'roche_marais', 0), dessin(d.rocher, 'roche_marais', 1), dessin(d.rocher, 'roche_marais', 2, 0.7),
        dessin(d.rocher, 'roche_marais', 4, l=2, h=2),
        copie(C, 3, 0, 1, 2, MARAIS), copie(C, 3, 2, regles=MARAIS), copie(C, 3, 3, regles=MARAIS),
        copie(C, 5, 8, 3, 2, MARAIS), copie(C, 5, 0, 1, 2, BOIS_MORT_MARAIS), copie(C, 5, 3, regles=BOIS_MORT_MARAIS),
        copie(B, 8, 8, 1, 2, MARAIS), copie(B, 9, 8, 1, 2, MARAIS), copie(B, 11, 8, 1, 2, MARAIS),
        copie(B, 1, 13, regles=MARAIS, bloque=False), copie(B, 7, 10, regles=MARAIS),
    ]


BIOMES = {
    'desert': {'nom': 'Désert', 'regles': DESERT, 'bati': DESERT_BATI, 'objets': _desert},
    'volcan': {'nom': 'Volcan', 'regles': VOLCAN, 'bati': VOLCAN_BATI, 'objets': _volcan},
    'foret': {'nom': 'Forêt profonde', 'regles': FORET, 'bati': FORET, 'objets': _foret},
    'marais': {'nom': 'Marais', 'regles': MARAIS, 'bati': MARAIS_BATI, 'objets': _marais},
}
