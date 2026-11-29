"""Recoloration par MATIÈRE : chaque pixel est rangé d'après sa teinte (herbe/feuillage, eau,
neige, sable, bois, pierre, poison) puis transformé par la règle de cette matière."""
import colorsys


def borne(x):
    return 0.0 if x < 0 else (1.0 if x > 1 else x)


def vers(t, cible, poids):
    """Rapproche une teinte de `cible` (degrés), en gardant une part de sa variation."""
    return t + (cible - t) * poids


def matiere(t, s, v):
    """t en degrés, s et v dans [0, 1]."""
    if s < 0.15 and v > 0.78 and 180 <= t < 265:
        return 'neige'          # le blanc de la neige des RTP est bleuté ; une toile de tente ne l'est pas
    if s < 0.12:
        return 'pierre'
    if (55 <= t < 170 and s > 0.18 and v > 0.10) or (45 <= t < 55 and s >= 0.75):
        return 'vert'           # (seconde clause : les blés et feuillages jaunes, trop saturés pour du sable)
    if 170 <= t < 255 and s > 0.15:
        return 'eau'
    if 255 <= t < 330 and s > 0.20:
        return 'poison'
    if 22 <= t < 55 and v > 0.45 and s < 0.75:
        return 'sable'
    if 5 <= t < 50:
        return 'bois'
    return 'autre'


def hsv(rgb):
    h, s, v = colorsys.rgb_to_hsv(rgb[0] / 255, rgb[1] / 255, rgb[2] / 255)
    return h * 360, s, v


def rgb(t, s, v):
    return tuple(round(c * 255) for c in colorsys.hsv_to_rgb((t % 360) / 360, borne(s), borne(v)))


def recoloreur(regles):
    """Fonction pixel → pixel. `regles` : matière → (t, s, v) → (t, s, v) ; absente = inchangé."""
    memo = {}

    def recolorer(pixel):
        r, g, b, a = pixel
        if a == 0 or not regles:
            return pixel
        cle = (r, g, b)
        if cle not in memo:
            t, s, v = hsv(cle)
            regle = regles.get(matiere(t, s, v))
            memo[cle] = cle if regle is None else rgb(*regle(t, s, v))
        return memo[cle] + (a,)

    return recolorer


def hex_rgb(code):
    code = code.lstrip('#')
    return tuple(int(code[i:i + 2], 16) for i in (0, 2, 4))


def melange(c1, c2, f):
    return tuple(round(a + (b - a) * f) for a, b in zip(c1, c2))


def rampe(codes, f):
    """Couleur interpolée sur une rampe de couleurs (sombre → clair), f dans [0, 1]."""
    couleurs = [hex_rgb(c) if isinstance(c, str) else c for c in codes]
    f = borne(f) * (len(couleurs) - 1)
    i = min(int(f), len(couleurs) - 2)
    return melange(couleurs[i], couleurs[i + 1], f - i)
