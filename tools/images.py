#!/usr/bin/env python3
"""Recadre, étalonne et exporte les photos en WebP (sans EXIF). Usage : python3 tools/images.py
Sources dans sources/photos/ (hors dépôt, liens dans SOURCES-PHOTOS.md)."""
import os, json
from concurrent.futures import ThreadPoolExecutor
from PIL import Image, ImageOps, ImageEnhance, ImageFilter
R = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
SRC, OUT = os.path.join(R, 'sources/photos'), os.path.join(R, 'assets/img')
W = [480, 900, 1400, 2000]
# nom : (source, cadre x0,y0,x1,y1 en fraction, saturation, chaleur)
MAP = {
  'hero':            ('7031581',  (.13, .20, 1, .93), .72, 1.07),
  'hero-mobile':     ('7031581',  (.50, .26, 1, .84), .72, 1.07),
  'cloture-ajouree': ('7031581',  (.62, .40, 1, .74), .76, 1.05),
  'cloture-facade':  ('7031594',  (.0, .33, .46, .72), .74, 1.05),
  'cloture-occultante': ('19977933', (.27, .534, .60, .645), .9, 1.02),
  'cloture-pleine':  ('12191313', (.02, .28, .98, .92), .80, 1.0),
  'cloture-rigide':  ('20182917', (.36, .44, 1, 1), .95, 1.03),
  'ensemble':        ('28927333', (0, .33, 1, .97), 1.05, 1.06),
  'cour-large':      ('8134845',  (0, .10, 1, 1), .82, 1.04),
  'cour-retour':     ('8134846',  (0, .12, 1, 1), .82, 1.04),
  'cour-paves':      ('24524484', (.0, .22, 1, 1), .85, 1.06),
  'entree-piliers':  ('8134821',  (0, .10, 1, 1), .82, 1.05),
  'pilier':          ('8134821',  (0, .12, .36, 1), .82, 1.05),
  'beton-allee':     ('wm-allee', (0, .02, 1, .635), .88, 1.03),
  'beton-grain':     ('wm-allee', (.02, .72, .62, 1), .90, 1.02),
  'beton-macro':     ('7794421',  (0, 0, 1, 1), 1.0, 1.04),
  'mur-pierre':      ('38137355', (0, 0, 1, 1), .85, 1.0),
  'mur-limite':      ('31300147', (0, .12, 1, 1), .78, 1.0),
  'muret':           ('38297062', (0, .30, 1, 1), .78, 1.0),
  'mur-briques':     ('19688828', (0, 0, 1, 1), .74, 1.0),
}
def one(kv):
    n, (s, c, sat, warm) = kv
    im = ImageOps.exif_transpose(Image.open(f'{SRC}/{s}.jpg')).convert('RGB'); w, h = im.size
    if s == 'wm-allee':   # numéro de maison adouci
        b = (int(.505*w), int(.258*h), int(.528*w), int(.278*h)); im.paste(im.crop(b).filter(ImageFilter.GaussianBlur(14)), b)
    im = im.crop((int(c[0]*w), int(c[1]*h), int(c[2]*w), int(c[3]*h)))
    im = ImageEnhance.Color(im).enhance(sat)
    r, g, b = im.split(); im = Image.merge('RGB', (r.point(lambda v: min(255, int(v*(1+(warm-1)*.6)))), g, b.point(lambda v: int(v*(2-warm)))))
    ws = [x for x in W if x < im.width*1.02] or [im.width]
    if im.width < 2000 and im.width - ws[-1] > 150: ws.append(im.width)
    for x in ws: im.resize((x, round(im.height*x/im.width)), Image.LANCZOS).save(f'{OUT}/{n}-{x}.webp', quality=76, method=5)
    if n == 'hero':
        ImageOps.fit(im, (1200, 630), Image.LANCZOS, centering=(.9, .8)).save(f'{OUT}/og.jpg', quality=82)
    return n, {'w': ws, 'r': round(im.height/im.width, 4)}
with ThreadPoolExecutor(3) as ex: d = dict(ex.map(one, MAP.items()))
json.dump(d, open(f'{OUT}/sizes.json', 'w'), indent=1)
for k, v in d.items(): print(k, v)
