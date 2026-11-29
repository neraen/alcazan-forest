#!/usr/bin/env python3
"""Images des systèmes de progression : bastion de guilde, reliques, banquier.

Tout est dessiné ici en SVG puis rendu en PNG par Chrome sans fenêtre (le mobile n'affiche pas de
SVG distant). Relancer après retouche :  python3 scripts/generer-images-progression.py
Le sprite du banquier est une recoloration 32×32 de `aubergiste.png`.
"""
import importlib.util
import math
import os
import random
import subprocess
import tempfile

RACINE = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
IMG = os.path.join(RACINE, 'alcazan-front-prod', 'public', 'img')
CHROME = '/Applications/Google Chrome.app/Contents/MacOS/Google Chrome'


def rendre(svg, largeur, hauteur, chemin):
    os.makedirs(os.path.dirname(chemin), exist_ok=True)
    with tempfile.TemporaryDirectory() as dossier:
        page = os.path.join(dossier, 'p.html')
        with open(page, 'w') as f:
            f.write('<!doctype html><meta charset="utf-8"><style>html,body{margin:0;background:transparent}svg{display:block}</style>' + svg)
        subprocess.run([CHROME, '--headless', '--disable-gpu', '--hide-scrollbars', '--force-device-scale-factor=1',
                        '--default-background-color=00000000', f'--window-size={largeur},{hauteur}',
                        f'--screenshot={chemin}', f'file://{page}'], check=True, stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)
    print(os.path.relpath(chemin, RACINE))


# ---------------------------------------------------------------- bastion
L, H = 960, 440


def sapins(graine, y, n, taille, couleur):
    r = random.Random(graine)
    out = ''
    for i in range(n):
        x = (i + r.uniform(0.1, 0.9)) * L / n
        h = taille * r.uniform(0.7, 1.25)
        w = h * 0.42
        for k in range(3):
            yy = y - h * (0.22 + 0.26 * k)
            ww = w * (1 - 0.24 * k)
            out += f'<path d="M{x:.0f} {yy - h * .34:.0f} L{x + ww / 2:.0f} {yy + h * .06:.0f} Q{x:.0f} {yy - h * .02:.0f} {x - ww / 2:.0f} {yy + h * .06:.0f}Z" fill="{couleur}"/>'
        out += f'<rect x="{x - h * .025:.0f}" y="{y - h * .2:.0f}" width="{h * .05:.1f}" height="{h * .2:.0f}" fill="{couleur}"/>'
    return out


def decor(lumiere):
    r = random.Random(7)
    etoiles = ''.join(f'<circle cx="{r.uniform(0, L):.0f}" cy="{r.uniform(0, 150):.0f}" r="{r.uniform(.5, 1.5):.1f}" fill="#dff3ee" opacity="{r.uniform(.2, .8):.2f}"/>' for _ in range(60))
    lucioles = ''.join(f'<circle cx="{r.uniform(60, 900):.0f}" cy="{r.uniform(220, 400):.0f}" r="{r.uniform(1.4, 2.8):.1f}" fill="#f7e08a" filter="url(#halo)" opacity="{.35 + .5 * lumiere:.2f}"/>' for _ in range(int(6 + 22 * lumiere)))
    return f'''
<defs>
 <linearGradient id="ciel" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#052029"/><stop offset=".55" stop-color="#0d4450"/><stop offset="1" stop-color="{'#c98a45' if lumiere > .8 else '#2a6b66'}"/></linearGradient>
 <linearGradient id="sol" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#1f4a36"/><stop offset="1" stop-color="#0a2419"/></linearGradient>
 <linearGradient id="bois" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#8a5c33"/><stop offset="1" stop-color="#4f3018"/></linearGradient>
 <linearGradient id="chaume" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#8f7a3c"/><stop offset="1" stop-color="#4b3d1d"/></linearGradient>
 <linearGradient id="pierre" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#8fa3a0"/><stop offset="1" stop-color="#4a5f5f"/></linearGradient>
 <radialGradient id="feu"><stop offset="0" stop-color="#ffe9a8"/><stop offset=".5" stop-color="#f2a53c" stop-opacity=".55"/><stop offset="1" stop-color="#f2a53c" stop-opacity="0"/></radialGradient>
 <filter id="halo" x="-300%" y="-300%" width="700%" height="700%"><feGaussianBlur stdDeviation="3" result="b"/><feMerge><feMergeNode in="b"/><feMergeNode in="SourceGraphic"/></feMerge></filter>
 <filter id="flou"><feGaussianBlur stdDeviation="14"/></filter>
</defs>
<rect width="{L}" height="{H}" fill="url(#ciel)"/>{etoiles}
<path d="M776 50 A36 36 0 1 1 744 116 A30 30 0 1 0 776 50Z" fill="#f6efcf" opacity=".92"/>
{sapins(1, 300, 20, 150, '#0f4047')}{sapins(2, 318, 15, 190, '#0a3038')}
<ellipse cx="480" cy="470" rx="720" ry="190" fill="url(#sol)"/>
<path d="M400 440 Q470 360 480 330 Q494 362 590 440Z" fill="#6b5638" opacity=".75"/>
{lucioles}'''


def ruine():
    r = random.Random(5)
    pierres = ''.join(f'<rect x="{r.uniform(290, 660):.0f}" y="{r.uniform(318, 372):.0f}" width="{r.uniform(18, 48):.0f}" height="{r.uniform(12, 26):.0f}" rx="6" fill="url(#pierre)" transform="rotate({r.uniform(-25, 25):.0f} 480 345)"/>' for _ in range(16))
    ronces = ''.join(f'<path d="M{x} 350 q{r.uniform(-30, 30):.0f} {-r.uniform(30, 80):.0f} {r.uniform(20, 70):.0f} {-r.uniform(10, 50):.0f}" stroke="#2f6b3d" stroke-width="5" fill="none" stroke-linecap="round"/>' for x in range(300, 680, 28))
    return f'''<g><path d="M318 350 L318 232 L352 250 L360 214 L384 238 L384 350Z" fill="url(#pierre)"/><path d="M580 350 L580 260 L606 240 L622 268 L642 252 L642 350Z" fill="url(#pierre)"/>
{pierres}<path d="M356 268 L566 330 L558 346 L350 286Z" fill="url(#bois)"/><path d="M430 352 L600 250 L612 262 L446 360Z" fill="#5c3a1f"/>{ronces}</g>'''


def fondations():
    dalles = ''.join(f'<rect x="{300 + i * 60}" y="{338 + (i % 2) * 2}" width="56" height="20" rx="4" fill="url(#pierre)"/>' for i in range(6))
    bornes = ''.join(f'<rect x="{x}" y="300" width="20" height="46" rx="4" fill="url(#pierre)"/>' for x in (300, 420, 530, 640))
    corde = '<path d="M310 306 Q365 322 430 306 Q485 320 540 306 Q600 320 650 306" stroke="#d8c08a" stroke-width="2.5" fill="none"/>'
    tas = '<g transform="translate(702 320)">' + ''.join(f'<circle cx="{(i % 4) * 22 + (i // 4) * 11}" cy="{-(i // 4) * 19 + 22}" r="11" fill="#9a6b3d" stroke="#5a3a1c" stroke-width="3"/>' for i in range(9)) + '</g>'
    return f'<g>{dalles}{bornes}{corde}{tas}</g>'


def charpente():
    poteaux = ''.join(f'<rect x="{x}" y="196" width="15" height="150" fill="url(#bois)"/>' for x in (306, 396, 486, 576, 646))
    fermes = ''.join(f'<path d="M{x} 200 L{x + 84} 122 L{x + 168} 200" stroke="#7c5029" stroke-width="11" fill="none" stroke-linejoin="round"/>' for x in (300, 400, 494))
    return f'''<g>{fondations()}{poteaux}<rect x="296" y="190" width="376" height="14" rx="3" fill="url(#bois)"/><rect x="296" y="262" width="376" height="9" fill="#6d4524"/>
<path d="M384 122 L580 122" stroke="#7c5029" stroke-width="11"/>{fermes}
<path d="M306 340 L396 262 M576 262 L646 340" stroke="#6d4524" stroke-width="8"/>
<path d="M690 350 L716 180 M728 350 L742 180 M696 310 L736 310 M701 270 L738 270 M706 230 L740 230" stroke="#b98d55" stroke-width="5"/></g>'''


def fenetre(x, y, w=34, h=46):
    return f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="{w / 2}" fill="#ffd878"/><rect x="{x}" y="{y}" width="{w}" height="{h}" rx="{w / 2}" fill="none" stroke="#4a2c14" stroke-width="5"/><path d="M{x + w / 2} {y} v{h} M{x} {y + h / 2} h{w}" stroke="#4a2c14" stroke-width="3"/>'


def halle(toit='url(#chaume)', enseigne=None):
    lanternes = ''.join(f'<g><line x1="{x}" y1="200" x2="{x}" y2="222" stroke="#3b2411" stroke-width="2"/><circle cx="{x}" cy="230" r="8" fill="#ffdf86" filter="url(#halo)"/><circle cx="{x}" cy="230" r="46" fill="url(#feu)" opacity=".55"/></g>' for x in (318, 642))
    racines = ''.join(f'<path d="M{x} 350 q{dx} -40 {dx * 2} 6" stroke="#5b3c20" stroke-width="10" fill="none" stroke-linecap="round"/>' for x, dx in ((300, -22), (326, -12), (640, 14), (662, 24)))
    return f'''<g><ellipse cx="480" cy="300" rx="260" ry="120" fill="#f2b04a" opacity=".16" filter="url(#flou)"/>
<rect x="300" y="196" width="360" height="154" fill="url(#bois)"/>{''.join(f'<line x1="300" y1="{y}" x2="660" y2="{y}" stroke="#43280f" stroke-width="2" opacity=".5"/>' for y in range(216, 350, 22))}
<rect x="292" y="338" width="376" height="18" rx="4" fill="url(#pierre)"/>
<path d="M262 206 Q480 {60} 698 206 Q480 176 262 206Z" fill="{toit}"/><path d="M262 206 Q480 176 698 206 L690 218 Q480 190 270 218Z" fill="#33260f"/>
<path d="M446 352 V278 Q480 240 514 278 V352Z" fill="#3b2411"/><path d="M452 352 V281 Q480 250 508 281 V352Z" fill="#f6c766"/><circle cx="480" cy="316" r="60" fill="url(#feu)" opacity=".5"/>
{fenetre(340, 246)}{fenetre(396, 246)}{fenetre(530, 246)}{fenetre(586, 246)}{lanternes}{racines}
<path d="M480 118 v-52" stroke="#5b3c20" stroke-width="5"/><path d="M482 68 q26 8 44 -2 q-8 14 0 26 q-22 8 -44 0Z" fill="#e3b64f"/>{enseigne or ''}</g>'''


def annexe(nom):
    if nom == 'forge':
        extra = '''<g transform="translate(690 250)"><rect width="104" height="100" fill="url(#pierre)"/><path d="M-12 4 L52 -48 L116 4Z" fill="#4a3a3a"/><rect x="66" y="-78" width="24" height="60" fill="url(#pierre)"/><path d="M76 -80 q-12 -26 4 -44 q18 -18 2 -46" stroke="#b9c6c4" stroke-width="9" fill="none" opacity=".4" stroke-linecap="round"/>
<path d="M24 100 V56 Q52 30 80 56 V100Z" fill="#2b1308"/><path d="M34 100 Q36 70 52 60 Q70 72 70 100Z" fill="#ff9a3c" filter="url(#halo)"/><circle cx="52" cy="84" r="70" fill="url(#feu)" opacity=".7"/>
<path d="M-60 92 h54 l-8 -14 h-40z M-46 92 v12 h30 v-12z" fill="#6d7f86"/></g>'''
        toit = '#6d4a44'
    elif nom == 'jardin':
        r = random.Random(3)
        fleurs = ''.join(f'<g transform="translate({r.uniform(90, 285) if i % 2 else r.uniform(675, 880):.0f} {r.uniform(330, 410):.0f})"><path d="M0 18 V0" stroke="#4f9a55" stroke-width="3"/><circle r="{r.uniform(5, 9):.0f}" fill="{r.choice(["#e98ab0", "#f2d488", "#9ad8f2", "#c79af0", "#f0a95c"])}"/><circle r="3" fill="#fff6d0"/></g>' for i in range(54))
        extra = f'<path d="M680 350 q60 -70 150 -8" stroke="#3f7a45" stroke-width="10" fill="none"/><path d="M110 360 q70 -80 170 -14" stroke="#3f7a45" stroke-width="10" fill="none"/>{fleurs}'
        toit = '#5c7a3c'
    elif nom == 'cartes':
        extra = '''<g transform="translate(668 120)"><rect y="60" width="92" height="172" fill="url(#pierre)"/><path d="M-12 64 L46 -6 L104 64Z" fill="#345a73"/><circle cx="46" cy="116" r="24" fill="#0b2f3a" stroke="#e3b64f" stroke-width="4"/><path d="M46 98 l7 18 l-7 18 l-7 -18z" fill="#e3b64f"/>
<path d="M46 -6 v-30 M30 -36 h44" stroke="#c9a24a" stroke-width="4"/><rect x="28" y="166" width="36" height="46" rx="4" fill="#ffd878"/></g>'''
        toit = '#3f5f78'
    else:
        tr = ''.join(f'<g transform="translate({x} 300)"><rect x="-16" y="30" width="32" height="26" fill="url(#pierre)"/><path d="M-14 -4 h28 q-2 22 -14 26 q-12 -4 -14 -26z" fill="#e3b64f"/><path d="M-14 0 q-12 2 -8 14 q4 6 10 2 M14 0 q12 2 8 14 q-4 6 -10 2" stroke="#e3b64f" stroke-width="4" fill="none"/><rect x="-3" y="20" width="6" height="10" fill="#b8892e"/></g>' for x in (150, 214, 742, 806, 870))
        extra = tr
        toit = '#6b4f7a'
    return halle(toit) + extra


def scene(corps, lumiere):
    return f'<svg xmlns="http://www.w3.org/2000/svg" width="{L}" height="{H}" viewBox="0 0 {L} {H}">{decor(lumiere)}{corps}</svg>'


BASTION = {
    'halte-0': scene(ruine(), 0.0), 'halte-1': scene(fondations(), 0.2),
    'halte-2': scene(charpente(), 0.45), 'halte-3': scene(halle(), 1.0),
    'terrain-0': scene(halle() + '<g transform="translate(700 316)"><path d="M0 34 h130" stroke="#d8c08a" stroke-width="3" stroke-dasharray="10 8"/><rect x="-6" y="4" width="8" height="34" fill="#9a6b3d"/><rect x="126" y="4" width="8" height="34" fill="#9a6b3d"/></g>', 0.7),
    'terrain-1': scene(halle() + '<g transform="translate(690 190)"><path d="M0 160 V20 M54 160 V20 M108 160 V20 M0 60 H108 M0 110 H108 M0 20 L54 -24 L108 20" stroke="#b98d55" stroke-width="9" fill="none"/></g>', 0.8),
    'forge-2': scene(annexe('forge'), 1.0), 'jardin-2': scene(annexe('jardin'), 1.0),
    'cartes-2': scene(annexe('cartes'), 1.0), 'galerie-2': scene(annexe('galerie'), 1.0),
}

# ---------------------------------------------------------------- reliques
RELIQUES = {
    'relique-larme-aube': '''<svg xmlns="http://www.w3.org/2000/svg" width="360" height="440" viewBox="0 0 360 440"><defs>
<radialGradient id="g" cx=".42" cy=".62" r=".7"><stop offset="0" stop-color="#fffdf0"/><stop offset=".35" stop-color="#ffd9a0"/><stop offset=".7" stop-color="#f08a7a"/><stop offset="1" stop-color="#7a3a78"/></radialGradient>
<radialGradient id="a"><stop offset="0" stop-color="#ffe7b0" stop-opacity=".9"/><stop offset="1" stop-color="#ffb070" stop-opacity="0"/></radialGradient>
<linearGradient id="o" x1="0" y1="0" x2="1" y2="1"><stop offset="0" stop-color="#fff0bc"/><stop offset=".5" stop-color="#d79a35"/><stop offset="1" stop-color="#7a4f14"/></linearGradient><filter id="b"><feGaussianBlur stdDeviation="5"/></filter></defs>
<ellipse cx="180" cy="250" rx="178" ry="180" fill="url(#a)" opacity=".7"/>
<path d="M180 34 C212 120 296 196 296 276 A116 116 0 0 1 64 276 C64 196 148 120 180 34Z" fill="url(#g)" stroke="#6d2f5e" stroke-width="4"/>
<path d="M180 70 C160 150 98 208 98 282" stroke="#fff" stroke-width="10" fill="none" opacity=".55" stroke-linecap="round" filter="url(#b)"/>
<path d="M214 168 C250 210 270 246 266 288" stroke="#ffe9c8" stroke-width="5" fill="none" opacity=".6" stroke-linecap="round"/>
<path d="M180 300 l14 -34 l14 34 l34 14 l-34 14 l-14 34 l-14 -34 l-34 -14z" transform="translate(-14 -8)" fill="#fffdf0" opacity=".9"/>
<path d="M62 280 Q40 330 92 384 Q140 424 180 424 Q220 424 268 384 Q320 330 298 280 Q306 340 252 372 Q214 394 180 392 Q146 394 108 372 Q54 340 62 280Z" fill="url(#o)" stroke="#5c3a10" stroke-width="3"/>
<path d="M180 34 q-14 -22 0 -32 q14 10 0 32z" fill="url(#o)"/></svg>''',
    'relique-coeur-ecorce': '''<svg xmlns="http://www.w3.org/2000/svg" width="380" height="420" viewBox="0 0 380 420"><defs>
<linearGradient id="e" x1="0" y1="0" x2="1" y2="1"><stop offset="0" stop-color="#9a6b3a"/><stop offset=".5" stop-color="#5c3a1c"/><stop offset="1" stop-color="#2b190b"/></linearGradient>
<radialGradient id="s"><stop offset="0" stop-color="#eaffc0"/><stop offset=".5" stop-color="#86e06a"/><stop offset="1" stop-color="#1f7a3f"/></radialGradient>
<radialGradient id="a"><stop offset="0" stop-color="#9cf07a" stop-opacity=".8"/><stop offset="1" stop-color="#9cf07a" stop-opacity="0"/></radialGradient></defs>
<ellipse cx="190" cy="214" rx="186" ry="186" fill="url(#a)" opacity=".5"/>
<path d="M190 382 C60 300 34 210 52 148 C72 84 146 70 190 136 C234 70 308 84 328 148 C346 210 320 300 190 382Z" fill="url(#e)" stroke="#241306" stroke-width="5"/>
<path d="M190 340 C112 282 92 214 104 172 C118 128 164 130 190 182 C216 130 262 128 276 172 C288 214 268 282 190 340Z" fill="url(#s)"/>
<g stroke="#2b190b" stroke-width="9" fill="none" stroke-linecap="round"><path d="M190 182 C186 220 206 250 190 340"/><path d="M196 236 C232 222 250 206 262 180"/><path d="M186 258 C150 240 132 220 122 190"/><path d="M194 290 C220 280 238 264 248 244"/></g>
<g stroke="#7d552b" stroke-width="4" fill="none" opacity=".8"><path d="M74 150 C60 210 90 290 150 344"/><path d="M306 150 C322 214 288 296 232 346"/><path d="M64 190 q-14 30 6 60"/><path d="M318 196 q10 34 -10 64"/></g>
<path d="M190 136 C186 92 206 60 246 44" stroke="#5c3a1c" stroke-width="13" fill="none" stroke-linecap="round"/>
<path d="M246 44 C262 12 310 14 330 30 C314 60 274 70 246 44Z" fill="#5fbf6a" stroke="#1f5a2c" stroke-width="3"/><path d="M220 62 C198 34 164 34 148 46 C160 76 196 84 220 62Z" fill="#8fd39a" stroke="#1f5a2c" stroke-width="3"/></svg>''',
    'relique-couronne-saison': '''<svg xmlns="http://www.w3.org/2000/svg" width="460" height="380" viewBox="0 0 460 380"><defs>
<linearGradient id="o" x1="0" y1="0" x2="1" y2="1"><stop offset="0" stop-color="#e9eef5"/><stop offset=".45" stop-color="#7f95a8"/><stop offset="1" stop-color="#2f4254"/></linearGradient>
<radialGradient id="p" cx=".35" cy=".3"><stop offset="0" stop-color="#fff"/><stop offset="1" stop-color="#5a7fd0"/></radialGradient><radialGradient id="q" cx=".35" cy=".3"><stop offset="0" stop-color="#fff"/><stop offset="1" stop-color="#5fbf6a"/></radialGradient>
<radialGradient id="r" cx=".35" cy=".3"><stop offset="0" stop-color="#fff"/><stop offset="1" stop-color="#e3b64f"/></radialGradient><radialGradient id="t" cx=".35" cy=".3"><stop offset="0" stop-color="#fff"/><stop offset="1" stop-color="#c4542e"/></radialGradient></defs>
<path d="M52 292 L22 112 L104 198 L148 52 L206 190 L230 22 L254 190 L312 52 L356 198 L438 112 L408 292 Q230 342 52 292Z" fill="url(#o)" stroke="#1c2a38" stroke-width="5" stroke-linejoin="round"/>
<path d="M52 292 Q230 342 408 292 L414 330 Q230 384 46 330Z" fill="url(#o)" stroke="#1c2a38" stroke-width="5"/>
<g stroke="#1c2a38" stroke-width="3"><circle cx="22" cy="108" r="14" fill="url(#p)"/><circle cx="148" cy="46" r="15" fill="url(#q)"/><circle cx="230" cy="18" r="16" fill="#12202b"/><circle cx="312" cy="46" r="15" fill="url(#r)"/><circle cx="438" cy="108" r="14" fill="url(#t)"/>
<path d="M230 222 l24 34 l-24 34 l-24 -34z" fill="#12202b"/><circle cx="140" cy="256" r="15" fill="url(#q)"/><circle cx="320" cy="256" r="15" fill="url(#r)"/><circle cx="84" cy="262" r="11" fill="url(#p)"/><circle cx="376" cy="262" r="11" fill="url(#t)"/></g>
<path d="M66 318 Q230 366 394 318" stroke="#dfe8f0" stroke-width="5" fill="none" opacity=".7"/>
<g fill="#4f6b3a" stroke="#24351a" stroke-width="2"><path d="M96 208 q-26 6 -34 34 q28 4 36 -18z"/><path d="M364 208 q26 6 34 34 q-28 4 -36 -18z"/></g></svg>''',
}

OCTAVE = '''<svg xmlns="http://www.w3.org/2000/svg" width="300" height="300" viewBox="0 0 300 300"><defs>
<radialGradient id="p" cx=".45" cy=".4"><stop offset="0" stop-color="#f6d3ae"/><stop offset="1" stop-color="#c98f66"/></radialGradient>
<linearGradient id="v" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#5a3a78"/><stop offset="1" stop-color="#2c1b44"/></linearGradient>
<linearGradient id="o" x1="0" y1="0" x2="1" y2="1"><stop offset="0" stop-color="#fff0bc"/><stop offset=".5" stop-color="#e3b64f"/><stop offset="1" stop-color="#8a6018"/></linearGradient></defs>
<path d="M34 300 Q40 214 110 204 L190 204 Q262 214 268 300Z" fill="url(#v)" stroke="#1b0f2c" stroke-width="4"/>
<path d="M120 204 L150 262 L182 204 L150 214Z" fill="#f3ead2" stroke="#8a7a56" stroke-width="2"/><path d="M134 226 q16 -10 32 0 l-6 12 q-10 -4 -20 0z" fill="#b23a3a"/>
<g fill="url(#o)" stroke="#6d4a12" stroke-width="2"><circle cx="92" cy="252" r="10"/><circle cx="206" cy="252" r="10"/><circle cx="84" cy="282" r="10"/><circle cx="214" cy="282" r="10"/></g>
<path d="M66 128 Q30 118 34 150 Q40 172 72 164Z M232 128 Q270 118 266 150 Q260 172 228 164Z" fill="url(#p)" stroke="#7a4d2c" stroke-width="3"/>
<path d="M68 122 Q70 48 150 48 Q232 48 232 122 Q236 214 150 218 Q64 214 68 122Z" fill="url(#p)" stroke="#7a4d2c" stroke-width="4"/>
<path d="M62 112 Q56 64 92 52 Q84 84 90 104Z M238 112 Q244 64 208 52 Q216 84 210 104Z" fill="#e9e4d8" stroke="#a59c86" stroke-width="3"/>
<path d="M84 60 Q90 8 150 8 Q212 8 216 60 Z" fill="url(#v)" stroke="#1b0f2c" stroke-width="4"/><path d="M60 62 Q150 34 240 62 Q240 76 228 74 Q150 52 72 74 Q60 76 60 62Z" fill="url(#v)" stroke="#1b0f2c" stroke-width="4"/><path d="M86 54 Q150 34 214 54 L214 64 Q150 44 86 64Z" fill="url(#o)"/>
<path d="M92 104 q18 -14 38 -2" stroke="#e9e4d8" stroke-width="9" fill="none" stroke-linecap="round"/><path d="M170 96 q22 -12 42 6" stroke="#e9e4d8" stroke-width="9" fill="none" stroke-linecap="round"/>
<ellipse cx="112" cy="126" rx="13" ry="9" fill="#fff"/><circle cx="115" cy="127" r="6" fill="#3b2a12"/>
<circle cx="190" cy="126" r="30" fill="#dff3ee" opacity=".55" stroke="url(#o)" stroke-width="7"/><ellipse cx="190" cy="126" rx="18" ry="15" fill="#fff"/><circle cx="193" cy="127" r="10" fill="#3b2a12"/><circle cx="197" cy="122" r="3.4" fill="#fff"/>
<path d="M218 140 Q250 170 236 232" stroke="url(#o)" stroke-width="3" fill="none"/>
<path d="M150 120 Q128 160 138 168 Q154 176 166 166 Q172 156 152 122Z" fill="#dba97f" stroke="#7a4d2c" stroke-width="3"/>
<path d="M96 184 Q122 168 150 178 Q178 168 206 184 Q236 172 238 158 Q220 208 180 198 Q160 196 150 188 Q140 196 120 198 Q80 208 62 158 Q66 172 96 184Z" fill="#e9e4d8" stroke="#a59c86" stroke-width="3"/>
<path d="M124 204 Q150 216 178 203" stroke="#7a3a2a" stroke-width="4" fill="none" stroke-linecap="round"/></svg>'''


def sprite_octave():
    spec = importlib.util.spec_from_file_location('tenues', os.path.join(RACINE, 'scripts', 'generer-tenues.py'))
    tenues = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(tenues)
    import colorsys
    pixels = tenues.lire(os.path.join(IMG, 'pnj', 'aubergiste.png'))

    def teindre(p):
        r, v, b, a = p
        if a == 0:
            return p
        t, s, val = colorsys.rgb_to_hsv(r / 255, v / 255, b / 255)
        t *= 360
        if 70 <= t <= 170 and s > .25:      # cheveux verts -> gris argent
            g = int(90 + 150 * val)
            return (g, g, min(255, g + 8), a)
        if 190 <= t <= 260 and s > .3 and val > .2:  # bleu -> violet
            nr, nv, nb = colorsys.hsv_to_rgb(275 / 360, s, val)
            return (int(nr * 255), int(nv * 255), int(nb * 255), a)
        if (t <= 20 or t >= 340) and s > .55:  # foulard rouge -> or
            nr, nv, nb = colorsys.hsv_to_rgb(45 / 360, s, min(1, val * 1.1))
            return (int(nr * 255), int(nv * 255), int(nb * 255), a)
        return p

    chemin = os.path.join(IMG, 'pnj', 'octaveSkin.png')
    tenues.ecrire(chemin, [[teindre(p) for p in ligne] for ligne in pixels])
    print(os.path.relpath(chemin, RACINE))


if __name__ == '__main__':
    for nom, svg in BASTION.items():
        rendre(svg, L, H, os.path.join(IMG, 'guilde', f'{nom}.png'))
    for nom, svg in RELIQUES.items():
        taille = svg.split('viewBox="0 0 ')[1].split('"')[0].split()
        rendre(svg, int(taille[0]), int(taille[1]), os.path.join(IMG, 'objet', f'{nom}.png'))
    rendre(OCTAVE, 300, 300, os.path.join(IMG, 'pnj', 'octave.png'))
    sprite_octave()
    # Le mobile n'affiche pas de SVG distant : les deux icônes du menu existent aussi en PNG.
    for nom in ('crown', 'coin'):
        source = open(os.path.join(IMG, 'icons', f'{nom}.svg')).read()
        source = source[source.index('<svg'):]
        rendre('<style>svg{width:128px;height:128px}</style>' + source, 128, 128, os.path.join(IMG, 'icons', f'{nom}.png'))
