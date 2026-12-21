#!/usr/bin/env python3
"""Carte de la zone d'intervention -> src/zone.svg
Fond : communes geo.api.gouv.fr (Licence Ouverte), lac et routes OpenStreetMap (ODbL). Données dans sources/carte/ (hors dépôt).
Zone colorée PROVISOIRE : communes à moins de RAYON_KM de Perthes et Saint-Dizier. À confirmer par le client."""
import json, math, os
from collections import Counter
R = os.path.dirname(os.path.dirname(os.path.abspath(__file__))); D = os.path.join(R, 'sources/carte')
CENTRES = [(4.822, 48.651), (4.949, 48.638)]   # Perthes, Saint-Dizier
RAYON_KM = 25
LON0, LON1, LAT0, LAT1 = 4.36, 5.40, 48.37, 48.90
KX = math.cos(math.radians(48.6)); W = 960; K = W/((LON1-LON0)*KX); H = round((LAT1-LAT0)*K)
P = lambda p: ((p[0]-LON0)*KX*K, (LAT1-p[1])*K)
km = lambda a, b: math.hypot((a[0]-b[0])*111.32*KX, (a[1]-b[1])*110.57)
VILLES = {  # nom : (ancrage, dx, dy)
  'Saint-Dizier': 'm', 'Perthes': 'w', 'Vitry-le-François': 's', 'Wassy': 'e', 'Bar-le-Duc': 'w', 'Ancerville': 'n',
  'Rives Dervoises': 's', 'Revigny-sur-Ornain': 'e', 'Sermaize-les-Bains': 'w', 'Éclaron-Braucourt-Sainte-Livière': 'e'}
COURT = {'Rives Dervoises': 'Montier-en-Der', 'Éclaron-Braucourt-Sainte-Livière': 'Éclaron', 'Revigny-sur-Ornain': 'Revigny'}
def rings(g): return [r for p in (g['coordinates'] if g['type'] == 'MultiPolygon' else [g['coordinates']]) for r in p[:1]]
def simp(pts, e):
    if len(pts) < 3: return pts
    (x1, y1), (x2, y2) = pts[0], pts[-1]; L = math.hypot(x2-x1, y2-y1) or 1e-9; best, bi = 0, 0
    for i in range(1, len(pts)-1):
        x, y = pts[i]; d = abs((x2-x1)*(y1-y)-(x1-x)*(y2-y1))/L if L > 1e-6 else math.hypot(x-x1, y-y1)
        if d > best: best, bi = d, i
    return simp(pts[:bi+1], e)[:-1]+simp(pts[bi:], e) if best > e else [pts[0], pts[-1]]
def chains(segs):
    """Contour extérieur : segments non partagés, remis bout à bout."""
    nxt = {}
    for a, b in segs: nxt.setdefault(a, []).append(b); nxt.setdefault(b, []).append(a)
    out, used = [], set()
    for a in list(nxt):
        for b in nxt[a]:
            if (a, b) in used: continue
            c = [a, b]; used |= {(a, b), (b, a)}
            while True:
                n = [x for x in nxt[c[-1]] if (c[-1], x) not in used]
                if not n: break
                used |= {(c[-1], n[0]), (n[0], c[-1])}; c.append(n[0])
            out.append(c)
    return out
def outline(polys):
    c = Counter()
    for r in polys:
        for a, b in zip(r, r[1:]): c[tuple(sorted((tuple(a), tuple(b))))] += 1
    return chains([k for k, n in c.items() if n == 1])
def path(ch, e=.7, close=False):
    d = ''
    for c in ch:
        q = [P(p) for p in c]
        if close: m = len(q)//2; q = simp(q[:m+1], e)[:-1]+simp(q[m:], e)
        else: q = simp(q, e)
        if len(q) > 2 or not close: d += 'M'+'L'.join(f'{x:.0f} {y:.0f}' for x, y in q)+('Z' if close else '')
    return d
near = lambda c: LON0-.12 < c[0] < LON1+.12 and LAT0-.12 < c[1] < LAT1+.12
zone, deps, pos, tot = [], {}, {}, []
for dep in ('52', '51', '55', '10'):
    for c in json.load(open(f'{D}/c{dep}.json')):
        p = c['centre']['coordinates']; rr = rings(c['contour']); deps.setdefault(dep, []).extend(rr)
        if c['nom'] in VILLES: pos[c['nom']] = p
        if min(km(p, q) for q in CENTRES) <= RAYON_KM: zone += rr; tot.append(c['nom'])
pos['Rives Dervoises'] = (4.768, 48.478); pos['Éclaron-Braucourt-Sainte-Livière'] = (4.850, 48.572)
def big(ch, km2=2):   # ignore les écarts minuscules entre deux fonds
    return [c for c in ch if abs(sum(a[0]*b[1]-b[0]*a[1] for a, b in zip(map(P, c), map(P, c[1:]+c[:1]))))/2 > km2*20]
zp = path(big(outline(zone)), .8, True)
dp = ''.join(f'<path d="{path(big(outline(r)), 1, True)}"/>' for r in deps.values())
lac = []
for e in json.load(open(f'{D}/der.json'))['elements']:
    for m in e.get('members', []) or [e]:
        if m.get('geometry') and m.get('role', 'outer') == 'outer': lac += [tuple(sorted(((a['lon'], a['lat']), (b['lon'], b['lat'])))) for a, b in zip(m['geometry'], m['geometry'][1:])]
lp = path(big(chains(list(dict.fromkeys(lac))), 8), .8, True)
rt = path([[(q['lon'], q['lat']) for q in w['geometry']] for w in json.load(open(f'{D}/roads.json'))['elements'] if 'N 4' in w['tags'].get('ref', '').split(';')], 1)
s = [f'<svg class="zmap" viewBox="0 0 {W} {H}" role="img" aria-label="Carte de la zone d’intervention autour de Saint-Dizier">',
     f'<g class="z-dep">{dp}</g><path class="z-in" d="{zp}"/><path class="z-road" d="{rt}"/><path class="z-lac" d="{lp}"/><g class="z-bord">{dp}</g><path class="z-edge" d="{zp}"/>']
for n, (lo, la) in {'MARNE': (4.665, 48.795), 'MEUSE': (5.115, 48.735), 'HAUTE-MARNE': (5.09, 48.535), 'AUBE': (4.45, 48.43)}.items():
    x, y = P((lo, la)); s.append(f'<text class="z-dn" x="{x:.0f}" y="{y:.0f}" text-anchor="middle">{n}</text>')
x, y = P((4.75, 48.565)); s.append(f'<text class="z-ln" x="{x:.0f}" y="{y:.0f}" text-anchor="middle">Lac du Der</text>')
for n, a in VILLES.items():
    x, y = P(pos[n]); t = COURT.get(n, n); k = 'z-main' if n == 'Saint-Dizier' else 'z-v'; r = 9 if k == 'z-main' else 5
    ax, dx, dy = {'e': ('start', r+6, 6), 'w': ('end', -r-6, 6), 's': ('middle', 0, r+20), 'n': ('start', 2, -r-7), 'm': ('middle', -6, r+26)}[a]
    s.append(f'<g class="{k}"><circle cx="{x:.0f}" cy="{y:.0f}" r="{r}"/><text x="{x+dx:.0f}" y="{y+dy:.0f}" text-anchor="{ax}">{t}</text></g>')
s.append('</svg>'); open(f'{R}/src/zone.svg', 'w').write(''.join(s))
print(W, H, len(''.join(s))//1024, 'Ko', len(tot), 'communes', sorted(pos)); json.dump(sorted(tot), open(f'{R}/src/communes.json', 'w'), ensure_ascii=False)
