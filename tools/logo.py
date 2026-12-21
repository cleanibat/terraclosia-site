#!/usr/bin/env python3
"""Logo Terraclosia redessiné en SVG d'après la maquette : cinq piquets à pointe sur une ligne de terrain.
Écrit src/marque.svg (symbole) et assets/logo/*.svg (texte vectorisé), plus les icônes."""
import os
from fontTools.ttLib import TTFont
from fontTools.varLib.instancer import instantiateVariableFont
from fontTools.pens.svgPathPen import SVGPathPen
from fontTools.pens.transformPen import TransformPen
R = os.path.dirname(os.path.dirname(os.path.abspath(__file__))); os.makedirs(f'{R}/assets/logo', exist_ok=True)
# Ligne de terrain : courbe de Bézier (haut du trait), les piquets s'arrêtent juste au-dessus
B = ((2, 73), (22, 52), (56, 40), (98, 47))
def ground(x):
    lo, hi = 0, 1
    for _ in range(40):
        t = (lo+hi)/2; X = sum(c*k for c, k in zip([p[0] for p in B], ((1-t)**3, 3*t*(1-t)**2, 3*t*t*(1-t), t**3)))
        lo, hi = (t, hi) if X < x else (lo, t)
    return sum(c*k for c, k in zip([p[1] for p in B], ((1-t)**3, 3*t*(1-t)**2, 3*t*t*(1-t), t**3)))
pk = ''
for x, top in ((8, 31), (24.5, 17), (41, 5), (57.5, 15), (74, 24)):
    w = 11; pk += f'M{x} {ground(x)-5.5:.1f}V{top+6.5}L{x+w/2} {top}L{x+w} {top+6.5}V{ground(x+w)-5.5:.1f}'
MARK = (f'<path d="{pk}" fill="none" stroke="currentColor" stroke-width="4.6" stroke-linejoin="miter" stroke-miterlimit="6"/>'
        '<path d="M1 75C22 52 56 39 99 46.5C58 45.5 26 56 1 75Z" fill="currentColor" stroke="currentColor" stroke-width="1.6" stroke-linejoin="round"/>')
open(f'{R}/src/marque.svg', 'w').write(f'<svg viewBox="0 0 100 78" aria-hidden="true">{MARK}</svg>')
f = TTFont(f'{R}/assets/fonts/commissioner.woff2')
def text(t, x, y, size, wght, flar=0, track=0):
    g = instantiateVariableFont(TTFont(f'{R}/assets/fonts/commissioner.woff2'), {'wght': wght, 'FLAR': flar, 'VOLM': 0})
    gs, cm, s = g.getGlyphSet(), g.getBestCmap(), size/g['head'].unitsPerEm; out = ''
    for ch in t:
        n = cm[ord(ch)]; p = SVGPathPen(gs, ntos=lambda v: f'{v:.1f}'.rstrip('0').rstrip('.')); gs[n].draw(TransformPen(p, (s, 0, 0, -s, x, y))); out += p.getCommands(); x += gs[n].width*s+track
    return out, x
name, x1 = text('Terraclosia', 112, 49, 58, 720, 60, -.6)
tag, _ = text('CLÔTURES', 113, 73, 13, 560, 0, 1); tag2, x2 = text('CLÔTURES · AMÉNAGEMENTS EXTÉRIEURS · MAÇONNERIE', 113, 73, 11.2, 560, 0, .55)
W = round(max(x1, x2)+2)
for k, (m, n, t, bg) in {'clair': ('#b9c85a', '#ffffff', '#e4e0d4', ''), 'fonce': ('#6a7a2b', '#1c1b19', '#5d5a50', '')}.items():
    open(f'{R}/assets/logo/terraclosia-{k}.svg', 'w').write(f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} 80" role="img" aria-label="Terraclosia"><g color="{m}">{MARK}</g><path fill="{n}" d="{name}"/><path fill="{t}" d="{tag2}"/></svg>')
open(f'{R}/assets/logo/icone.svg', 'w').write(f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 128 128"><rect width="128" height="128" rx="26" fill="#1c1b19"/><g color="#b9c85a" transform="translate(16 27) scale(.96)">{MARK}</g></svg>')
print(W, len(name))
