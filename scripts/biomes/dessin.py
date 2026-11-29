"""Objets DESSINÉS par code, dans l'esprit des RTP (volumes ombrés, lumière en haut à gauche,
contour sombre, ombre portée translucide) : cactus, rochers, cheminées volcaniques, fissures de
lave, roseaux, rides de sable, lucioles, bulles.

Principe : chaque primitive (tube, ellipsoïde) écrit dans un tampon de NORMALES ; l'ombrage
(rampe de couleurs + texture) et le contour sont appliqués ensuite. Tout est déterministe
(`graine`) : relancer le script redonne les mêmes pixels.
"""
import math

from couleurs import borne, hex_rgb, rampe
from png import vide

LUMIERE = (lambda v: tuple(c / math.sqrt(sum(x * x for x in v)) for c in v))((-0.55, -0.7, 0.55))


def bruit(x, y, graine=0):
    n = (x * 374761393 + y * 668265263 + graine * 1442695041) & 0xffffffff
    n = ((n ^ (n >> 13)) * 1274126177) & 0xffffffff
    return ((n ^ (n >> 16)) & 0xffff) / 65535


def bruit_lisse(x, y, echelle, graine=0):
    """Bruit de valeur interpolé (texture douce)."""
    fx, fy = x / echelle, y / echelle
    x0, y0 = math.floor(fx), math.floor(fy)
    tx, ty = fx - x0, fy - y0
    tx, ty = tx * tx * (3 - 2 * tx), ty * ty * (3 - 2 * ty)
    a, b = bruit(x0, y0, graine), bruit(x0 + 1, y0, graine)
    c, d = bruit(x0, y0 + 1, graine), bruit(x0 + 1, y0 + 1, graine)
    return (a + (b - a) * tx) * (1 - ty) + (c + (d - c) * tx) * ty


class Volume:
    """Tampon de normales d'un sprite : (x, y) → (z, nx, ny, nz, matière, travers)."""

    def __init__(self, largeur, hauteur):
        self.largeur, self.hauteur = largeur, hauteur
        self.points = {}

    def poser(self, x, y, z, normale, matiere, travers=0.0):
        if 0 <= x < self.largeur and 0 <= y < self.hauteur:
            actuel = self.points.get((x, y))
            if actuel is None or z >= actuel[0]:
                self.points[(x, y)] = (z, *normale, matiere, travers)

    def tube(self, ax, ay, bx, by, r, matiere, z0=0.0, r_fin=None):
        """Cylindre arrondi de A à B (rayon r, éventuellement r_fin en B)."""
        r_fin = r if r_fin is None else r_fin
        dx, dy = bx - ax, by - ay
        longueur2 = dx * dx + dy * dy or 1e-9
        rmax = max(r, r_fin)
        for y in range(int(min(ay, by) - rmax) - 1, int(max(ay, by) + rmax) + 2):
            for x in range(int(min(ax, bx) - rmax) - 1, int(max(ax, bx) + rmax) + 2):
                px, py = x + 0.5, y + 0.5
                t = borne(((px - ax) * dx + (py - ay) * dy) / longueur2)
                cx, cy = ax + t * dx, ay + t * dy
                rr = r + (r_fin - r) * t
                ex, ey = px - cx, py - cy
                d = math.hypot(ex, ey)
                if d <= rr:
                    nz = math.sqrt(max(0.0, 1 - (d / rr) ** 2))
                    travers = (dx * ey - dy * ex) / (math.sqrt(longueur2) * rr)
                    self.poser(x, y, z0 + nz * rr, (ex / rr, ey / rr, nz), matiere, travers)

    def ellipsoide(self, cx, cy, rx, ry, matiere, z0=0.0, angle=0.0, deforme=None, coupe_bas=None, aplati=1.0):
        """Ellipsoïde vu de face ; `deforme(θ)` module le rayon (rochers), `coupe_bas` tronque."""
        ca, sa = math.cos(angle), math.sin(angle)
        rmax = max(rx, ry) * 1.4
        for y in range(int(cy - rmax) - 1, int(cy + rmax) + 2):
            if coupe_bas is not None and y > coupe_bas:
                continue
            for x in range(int(cx - rmax) - 1, int(cx + rmax) + 2):
                px, py = x + 0.5 - cx, y + 0.5 - cy
                u, v = px * ca + py * sa, -px * sa + py * ca
                facteur = deforme(math.atan2(v, u)) if deforme else 1.0
                qx, qy = u / (rx * facteur), v / (ry * facteur)
                d2 = qx * qx + qy * qy
                if d2 <= 1:
                    nz = math.sqrt(1 - d2) * aplati
                    nx, ny = qx * ca - qy * sa, qx * sa + qy * ca
                    n = math.sqrt(nx * nx + ny * ny + nz * nz) or 1
                    self.poser(x, y, z0 + nz * min(rx, ry), (nx / n, ny / n, nz / n), matiere, qx)

    def rendre(self, matieres, graine=0, contour=0.55):
        """Ombre chaque point avec sa matière puis trace le contour. Renvoie une image RGBA."""
        image = vide(self.largeur, self.hauteur)
        for (x, y), (z, nx, ny, nz, nom, travers) in self.points.items():
            m = matieres[nom]
            lum = nx * LUMIERE[0] + ny * LUMIERE[1] + nz * LUMIERE[2]
            f = m.get('ambiant', 0.18) + (1 - m.get('ambiant', 0.18)) * borne(lum)
            if m.get('cotes'):
                f += m['cotes'] * math.cos(travers * math.pi * m.get('nb_cotes', 3))
            if m.get('texture'):
                f += m['texture'] * (bruit_lisse(x, y, m.get('grain', 3), graine) - 0.5)
            couleur = rampe(m['rampe'], f)
            if m.get('mousse') and ny < -0.25 and bruit_lisse(x, y, 4, graine + 7) > 0.45:
                couleur = rampe(m['mousse'], f)
            if m.get('picots') and bruit(x, y, graine + 3) > 1 - m['picots'] and f > 0.35:
                couleur = hex_rgb(m.get('couleur_picots', '#f2edc8'))
            image[y][x] = couleur + (255,)
        for (x, y), point in self.points.items():
            m = matieres[point[4]]
            if m.get('sans_contour'):
                continue
            if any((x + dx, y + dy) not in self.points for dx, dy in ((1, 0), (-1, 0), (0, 1), (0, -1))):
                r, g, b, a = image[y][x]
                sombre = hex_rgb(m['rampe'][0])
                image[y][x] = tuple(round(c * (1 - contour) + s * contour * 0.6) for c, s in zip((r, g, b), sombre)) + (a,)
        return image


# --- Petites aides de composition ------------------------------------------------------------

def ombre(image, cx, cy, rx, ry, alpha=85):
    """Ombre portée translucide au pied d'un objet (comme celles des planches RTP)."""
    for y in range(int(cy - ry) - 1, int(cy + ry) + 2):
        for x in range(int(cx - rx) - 1, int(cx + rx) + 2):
            if 0 <= y < len(image) and 0 <= x < len(image[0]):
                d = ((x + 0.5 - cx) / rx) ** 2 + ((y + 0.5 - cy) / ry) ** 2
                if d <= 1:
                    a = round(alpha * min(1.0, (1 - d) * 2.2))
                    if a > image[y][x][3]:
                        image[y][x] = (0, 0, 0, a)
    return image


def superposer(dessous, dessus):
    from png import coller
    return coller(dessous, dessus, 0, 0)


def point(image, x, y, couleur, alpha=255):
    if 0 <= y < len(image) and 0 <= x < len(image[0]):
        image[y][x] = tuple(couleur) + (alpha,)


def halo(image, cx, cy, rayon, couleur, alpha_max):
    """Lueur douce (sous l'objet) : alpha décroissant avec la distance."""
    c = hex_rgb(couleur)
    for y in range(int(cy - rayon), int(cy + rayon) + 1):
        for x in range(int(cx - rayon), int(cx + rayon) + 1):
            if 0 <= y < len(image) and 0 <= x < len(image[0]):
                d = math.hypot(x + 0.5 - cx, y + 0.5 - cy) / rayon
                if d < 1:
                    a = round(alpha_max * (1 - d) ** 2)
                    if a > image[y][x][3]:
                        image[y][x] = c + (a,)
    return image


# --- Matières ---------------------------------------------------------------------------------

MATIERES = {
    'cactus': {'rampe': ['#18301e', '#2c522e', '#47763e', '#6a9652', '#a0bf78'], 'cotes': 0.10, 'nb_cotes': 3,
               'texture': 0.08, 'picots': 0.05},
    'cactus_raquette': {'rampe': ['#1c3a1c', '#356630', '#58903f', '#86b955', '#c2dd86'], 'texture': 0.12, 'grain': 2,
                        'picots': 0.04},
    'fruit_cactus': {'rampe': ['#5a0f2a', '#9c1f45', '#d2486a', '#f08aa0']},
    'fleur_jaune': {'rampe': ['#7a4a08', '#c98a12', '#f2c335', '#fff08a'], 'sans_contour': True},
    'gres': {'rampe': ['#5a3a1c', '#8c6034', '#b98d52', '#d9b779', '#f1dca6'], 'texture': 0.16, 'grain': 3},
    'obsidienne': {'rampe': ['#0c0a12', '#1d1726', '#352a44', '#5b4a72', '#a693c4'], 'texture': 0.10, 'grain': 2},
    'basalte': {'rampe': ['#120d0b', '#271d18', '#3f302a', '#5c4a40', '#857063'], 'texture': 0.18, 'grain': 3},
    'roche_moussue': {'rampe': ['#1d2420', '#38403a', '#5a645c', '#848f84', '#b3bdb0'], 'texture': 0.16, 'grain': 3,
                      'mousse': ['#14301a', '#24502a', '#3c7535', '#62994a', '#8fbf63']},
    'roche_marais': {'rampe': ['#1c1f17', '#343a2b', '#535b42', '#76805c', '#9ea67c'], 'texture': 0.18, 'grain': 3,
                     'mousse': ['#1d2a12', '#32461c', '#4d6526', '#6e8a35', '#93ad4f']},
    'tige_roseau': {'rampe': ['#1f2a14', '#36461f', '#55683a', '#7d8e52'], 'ambiant': 0.3},
    'massette': {'rampe': ['#2a160a', '#4f2c14', '#7a4a26', '#a8754a']},
}


# --- Objets -----------------------------------------------------------------------------------

def saguaro(graine=0, fleurs=False):
    """Grand cactus à bras, 1 × 2 tuiles."""
    v = Volume(48, 96)
    bras_g, bras_d = 52 + graine % 3 * 4, 40 + graine % 2 * 6
    v.tube(24, 14, 24, 86, 8.5, 'cactus')
    v.tube(24, bras_g, 12, bras_g, 5, 'cactus', z0=-2)
    v.tube(12, bras_g, 12, bras_g - 20 + graine % 2 * 4, 5, 'cactus', z0=-2)
    if graine % 3 != 2:
        v.tube(24, bras_d, 36, bras_d, 5, 'cactus', z0=-2)
        v.tube(36, bras_d, 36, bras_d - 16, 5, 'cactus', z0=-2)
    image = ombre(vide(48, 96), 25, 88, 16, 5)
    image = superposer(image, v.rendre(MATIERES, graine))
    if fleurs:
        for (x, y) in ((22, 12), (26, 11), (11, bras_g - 22 + graine % 2 * 4)):
            for dx, dy in ((0, 0), (1, 0), (0, 1), (1, 1), (-1, 0), (0, -1)):
                point(image, x + dx, y + dy, hex_rgb('#f6d24a' if (dx + dy) % 2 else '#e8607a'))
    return image


def cactus_tonneau(graine=0):
    """Cactus en boule, côtelé, couronne de fleurs."""
    v = Volume(48, 48)
    v.ellipsoide(24, 30, 12 + graine % 2, 14, 'cactus', aplati=0.9)
    image = ombre(vide(48, 48), 25, 42, 14, 4)
    rendu = v.rendre({**MATIERES, 'cactus': {**MATIERES['cactus'], 'cotes': 0.14, 'nb_cotes': 2.5}}, graine)
    image = superposer(image, rendu)
    for i in range(5):
        a = i / 5 * math.pi * 2
        x, y = 24 + round(math.cos(a) * 4), 17 + round(math.sin(a) * 2)
        for dx, dy in ((0, 0), (1, 0), (0, 1)):
            point(image, x + dx, y + dy, hex_rgb('#f4c43c' if i % 2 else '#e85a6e'))
    return image


def figuier_barbarie(graine=0):
    """Cactus à raquettes (figuier de Barbarie), fruits roses."""
    v = Volume(48, 48)
    raquettes = [(24, 33, 9, 12, 0.0), (15, 20, 7, 9, -0.5), (32, 18, 7, 9, 0.45), (24, 11, 5, 7, 0.1)]
    for i, (cx, cy, rx, ry, a) in enumerate(raquettes[:3 + graine % 2]):
        v.ellipsoide(cx, cy, rx, ry, 'cactus_raquette', z0=i, angle=a, aplati=0.55)
    for (cx, cy) in ((11, 12), (36, 10), (20, 22))[:2 + graine % 2]:
        v.ellipsoide(cx, cy, 2.5, 3, 'fruit_cactus', z0=20)
    image = ombre(vide(48, 48), 25, 44, 15, 4)
    return superposer(image, v.rendre(MATIERES, graine))


def rocher(matiere, graine=0, taille=1.0, largeur=48, hauteur=48):
    """Rocher facetté : ellipsoïde déformé par un bruit d'angle."""
    v = Volume(largeur, hauteur)
    phases = [bruit(graine, k, 11) * math.pi * 2 for k in range(4)]

    def deforme(theta):
        return 1 + 0.10 * math.sin(3 * theta + phases[0]) + 0.07 * math.sin(5 * theta + phases[1]) \
            + 0.05 * math.sin(7 * theta + phases[2])

    cx, base = largeur / 2, hauteur - 7
    rx, ry = 17 * taille * largeur / 48, 13 * taille * hauteur / 48
    v.ellipsoide(cx, base - ry + 2, rx, ry, matiere, deforme=deforme, aplati=0.8)
    if graine % 2 == 0:
        v.ellipsoide(cx + rx * 0.55, base - ry * 0.45, rx * 0.45, ry * 0.5, matiere, z0=-4, deforme=deforme, aplati=0.8)
    image = ombre(vide(largeur, hauteur), cx + 2, base, rx * 1.05, 4.5)
    return superposer(image, v.rendre(MATIERES, graine, contour=0.6))


def cheminee_volcanique(graine=0):
    """Cône de basalte crachant sa fumée, cratère incandescent ; 1 × 2 tuiles."""
    image = vide(48, 96)
    image = ombre(image, 25, 90, 20, 5)
    v = Volume(48, 96)
    sommet, pied = 50, 90
    for y in range(sommet, pied):
        demi = 6 + (y - sommet) * 0.42
        for x in range(int(24 - demi) - 1, int(24 + demi) + 2):
            u = (x + 0.5 - 24) / demi
            if abs(u) <= 1:
                nz = math.sqrt(1 - u * u)
                n = math.sqrt(u * u + 0.35 ** 2 + nz * nz)
                v.poser(x, y, nz, (u / n, -0.35 / n, nz / n), 'basalte', u)
    image = superposer(image, v.rendre(MATIERES, graine, contour=0.6))
    halo(image, 24, sommet, 14, '#ff7a1a', 120)
    for y in range(sommet - 3, sommet + 4):
        for x in range(16, 33):
            d = ((x + 0.5 - 24) / 7.5) ** 2 + ((y + 0.5 - sommet) / 3) ** 2
            if d <= 1:
                image[y][x] = rampe(['#7a1406', '#e0461a', '#ffb030', '#fff3a0'], 1 - d) + (255,)
    for y in range(sommet + 3, pied - 6):
        x = 24 + round(math.sin(y / 5 + graine) * 2)
        if bruit(x, y, graine) > 0.35:
            image[y][x] = hex_rgb('#e0461a' if y % 3 else '#ffb030') + (255,)
    for k in range(5):
        cx = 24 + math.sin(k * 1.3 + graine) * 5
        cy = sommet - 8 - k * 8
        r = 5 + k * 1.3
        for y in range(int(cy - r), int(cy + r) + 1):
            for x in range(int(cx - r), int(cx + r) + 1):
                if 0 <= y < 96 and 0 <= x < 48:
                    d = math.hypot(x + 0.5 - cx, y + 0.5 - cy) / r
                    if d < 1 and image[y][x][3] < 200:
                        gris = 70 + round(50 * (1 - d) + 30 * bruit_lisse(x, y, 3, graine))
                        image[y][x] = (gris, gris - 4, gris - 8, round((150 - k * 22) * (1 - d * d)))
    return image


def _distance_segment(px, py, ax, ay, bx, by):
    dx, dy = bx - ax, by - ay
    t = borne(((px - ax) * dx + (py - ay) * dy) / (dx * dx + dy * dy or 1e-9))
    return math.hypot(px - ax - t * dx, py - ay - t * dy)


def fissure_lave(graine=0):
    """Fissure incandescente à poser sur le sol (traversable)."""
    segments, pile = [], [(4 + bruit(graine, 1) * 10, 6 + bruit(graine, 2) * 36, 0.0, 0)]
    while pile:
        x, y, angle, profondeur = pile.pop()
        for _ in range(11 - profondeur * 3):
            angle += (bruit(int(x), int(y), graine) - 0.5) * 1.1
            nx, ny = x + math.cos(angle) * 5, y + math.sin(angle) * 5
            if not (2 < nx < 46 and 2 < ny < 46):
                break
            segments.append((x, y, nx, ny, 1.0 - profondeur * 0.3))
            if profondeur < 2 and bruit(int(nx), int(ny), graine + 5) > 0.72:
                pile.append((nx, ny, angle + (0.9 if bruit(int(nx), 1, graine) > 0.5 else -0.9), profondeur + 1))
            x, y = nx, ny
    if len(segments) < 8:
        return fissure_lave(graine + 101)
    image = vide(48, 48)
    for y in range(48):
        for x in range(48):
            best = min((_distance_segment(x + 0.5, y + 0.5, *s[:4]) / s[4] for s in segments), default=99)
            if best < 1.0:
                image[y][x] = hex_rgb('#fff1a0') + (255,)
            elif best < 1.9:
                image[y][x] = hex_rgb('#ffa62b') + (255,)
            elif best < 2.7:
                image[y][x] = hex_rgb('#d8401a') + (255,)
            elif best < 4.0:
                image[y][x] = hex_rgb('#1a0c08') + (round(170 * (4.0 - best) / 1.3),)
            elif best < 7:
                image[y][x] = hex_rgb('#b0300c') + (round(55 * (7 - best) / 3),)
    return image


def roseaux(graine=0, hauteur=48, massettes=True):
    """Touffe de roseaux / massettes (bord d'eau, marais)."""
    v = Volume(48, hauteur)
    base = hauteur - 4
    n = 6 + graine % 3
    for k in range(n):
        x0 = 10 + bruit(k, graine, 1) * 28
        haut = base - (hauteur * (0.55 + 0.4 * bruit(k, graine, 2)))
        penche = (bruit(k, graine, 3) - 0.5) * 10
        v.tube(x0, base, x0 + penche, haut, 1.3, 'tige_roseau', z0=k * 0.1, r_fin=0.8)
        if massettes and k % 2 == 0:
            v.tube(x0 + penche * 0.95, haut + 3, x0 + penche * 0.9, haut + 11, 2.4, 'massette', z0=5)
    for k in range(4):
        x0 = 14 + bruit(k, graine, 7) * 20
        sens = -1 if k % 2 else 1
        v.tube(x0, base, x0 + sens * 12, base - hauteur * 0.35, 1.6, 'tige_roseau', z0=-1, r_fin=0.6)
    image = ombre(vide(48, hauteur), 24, base, 16, 3, 60)
    return superposer(image, v.rendre(MATIERES, graine, contour=0.35))


def rides_de_sable(graine=0):
    """Rides de dune à poser sur le sable (traversable)."""
    image = vide(48, 48)
    for k in range(3):
        y0 = 9 + k * 14 + bruit(k, graine) * 4
        phase = bruit(k, graine, 2) * 6
        for x in range(2, 46):
            if bruit(x, k, graine) < 0.08:
                continue
            y = round(y0 + 3 * math.sin(x / 7 + phase))
            point(image, x, y, hex_rgb('#fff2c4'), 120)
            point(image, x, y + 1, hex_rgb('#a8783c'), 90)
    return image


def lucioles(graine=0, couleur='#d8ff7a'):
    """Points lumineux (sous-bois, marais) — traversable."""
    image = vide(48, 48)
    for k in range(5):
        x, y = int(5 + bruit(k, 1, graine) * 38), int(5 + bruit(k, 2, graine) * 38)
        halo(image, x, y, 7, couleur, 150)
        for dx, dy in ((1, 0), (0, 1), (-1, 0), (0, -1)):
            point(image, x + dx, y + dy, hex_rgb(couleur), 220)
        point(image, x, y, hex_rgb('#ffffe6'))
    return image


def bulles(graine=0):
    """Bulles de gaz à la surface d'une eau croupie — traversable."""
    image = vide(48, 48)
    for k in range(4):
        cx, cy, r = 8 + bruit(k, 1, graine) * 32, 8 + bruit(k, 2, graine) * 32, 1.8 + bruit(k, 3, graine) * 2.2
        for y in range(int(cy - r) - 1, int(cy + r) + 2):
            for x in range(int(cx - r) - 1, int(cx + r) + 2):
                d = math.hypot(x + 0.5 - cx, y + 0.5 - cy) / r
                if d <= 1:
                    reflet = x + 0.5 - cx < -r * 0.2 and y + 0.5 - cy < -r * 0.2
                    image[y][x] = (hex_rgb('#e9f5c8') + (230,)) if reflet else \
                        (hex_rgb('#7f9a45') + (round(120 + 100 * d),))
    return image
