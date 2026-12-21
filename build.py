#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Générateur du site Terraclosia.
  python3 build.py            -> dist/  (production, indexable)
  python3 build.py --preview  -> docs/  (aperçu GitHub Pages : noindex, formulaire simulé)"""
import os, sys, json, shutil, html, hashlib, datetime
sys.dont_write_bytecode = True
R = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, R+'/src')
from data import *  # noqa
PREVIEW = '--preview' in sys.argv
BASE = '/terraclosia-site/' if PREVIEW else '/'
SITE = PREVIEW_URL if PREVIEW else DOMAIN
OUT = f"{R}/{'docs' if PREVIEW else 'dist'}"
rd = lambda p: open(f'{R}/{p}', encoding='utf-8').read()
SIZES = json.loads(rd('assets/img/sizes.json')); CSS = rd('src/site.css'); JS = rd('src/site.js'); MARK = rd('src/marque.svg')
VER = hashlib.md5((CSS+JS).encode()).hexdigest()[:8]
E = lambda s: html.escape(s, quote=True)
u = lambda p='': BASE+p
strip = lambda s: s.replace('<em>', '').replace('</em>', '')
PAGES = []
im_u = lambda n, w: u('assets/img/%s-%s.webp' % (n, w))
srcset = lambda n: ', '.join('%s %sw' % (im_u(n, w), w) for w in SIZES[n]['w'])

def ico(n, w=1.9):
    p = {
     'cloture': '<path d="M3 21V8l2.5-3L8 8v13M10 21V8l2.500-3L15 8v13M17 21V8l2-2.600L21 8v13M1.500 12h21M1.500 17h21"/>',
     'cour': '<path d="M7 5h10l5 15H2zM12 5v15M9.800 5 7 20M14.200 5 17 20M5.600 9.500h12.800M3.900 14.500h16.200"/>',
     'beton': '<path d="M6.300 4.500 9.500 4l2 2.600-1.800 2.900-3.500-.3L4.800 7zM15 5l3.600.4 1.400 3-2.300 2.200-3.300-1.300-.9-2.500zM4 13l3-1 2.400 2.200-.9 3.200-3.400.6-2-2.500zM13 12.700l3.300.5 1.300 2.900-2.100 3.100-3.700-.5-1.300-3.200zM19.600 14l1.900 1.200v2.500l-1.600 1.100"/>',
     'maconnerie': '<path d="M2.500 5h19v14h-19zM2.500 9.700h19M2.500 14.400h19M9 5v4.700M15.500 5v4.700M6 9.700v4.700M12.200 9.700v4.700M18.300 9.700v4.700M9 14.400V19M15.500 14.400V19"/>',
     'tel': '<path d="M5 3.500h3.600l1.700 4.500-2.200 1.500a13 13 0 0 0 6.400 6.400l1.500-2.200 4.500 1.700V19a2 2 0 0 1-2.200 2A17.500 17.500 0 0 1 3 5.700a2 2 0 0 1 2-2.200z"/>',
     'pin': '<path d="M12 21.500s7-6.600 7-12a7 7 0 1 0-14 0c0 5.400 7 12 7 12z"/><circle cx="12" cy="9.500" r="2.500"/>',
     'go': '<path d="M4 12h15M13 6l6 6-6 6"/>', 'bas': '<path d="m6 9 6 6 6-6"/>',
     'soin': '<path d="M12 2.500 14.500 5l3.500-.2.300 3.500L21 10.500 19.200 13.500l.6 3.400-3.400.9L14.400 21 12 19.800 9.600 21l-2-3.200-3.400-.9.6-3.400L3 10.500l2.700-2.200.300-3.500 3.500.2z"/><path d="m8.500 11.800 2.500 2.500 4.500-4.800"/>',
     'parole': '<path d="M3 4.500h18v12H11l-5 4v-4H3z"/><path d="M7.500 8.800h9M7.500 12.300h6"/>',
     'feuille': '<path d="M20.500 3.500C9 3.500 4 9 4 14.500c0 3 1.800 5 4.800 5 6 0 11.700-5 11.700-16z"/><path d="M3 21.500c2-5 5.500-8.500 10-11"/>',
    }[n]
    return f'<svg viewBox="0 0 24 24" width="24" height="24" fill="none" stroke="currentColor" stroke-width="{w}" stroke-linejoin="round" stroke-linecap="round" aria-hidden="true">{p}</svg>'

def img(n, alt='', sizes='100vw', eager=False, pos='', cls=''):
    s = SIZES[n]; big = s['w'][min(1, len(s['w'])-1)]
    a = f' style="object-position:{pos}"' if pos else ''
    return (f'<img src="{im_u(n, big)}" srcset="{srcset(n)}" sizes="{sizes}" '
            f'width="{big}" height="{round(big*s["r"])}" alt="{E(alt)}"{f" class={cls!r}" if cls else ""}{a} '+('fetchpriority="high"' if eager else 'loading="lazy" decoding="async"')+'>')

def btn_devis(t='Demander un devis gratuit', href='#devisForm', cls=''): return f'<a class="btn {cls}" href="{href}">{t}</a>'
def btn_tel(cls='btn-o', t=TEL): return f'<a class="btn {cls}" href="tel:{TEL_INT}">{ico("tel")}<span>{t}</span></a>'

def header(cur):
    sub = ''.join(f'<li><a href="{u(s["slug"]+"/")}"{" aria-current=page" if cur == s["slug"] else ""}>{ico(s["icone"])}{s["nom"]}</a></li>' for s in SERVICES)
    rea = f'<li><a href="{u()}#realisations">Nos réalisations</a></li>' if REALISATIONS else ''
    home = '' if cur == 'accueil' else u()
    return f'''<a class="skip" href="#contenu">Aller au contenu</a>
<header class="hdr"><div class="wrap hdr-in">
<a class="logo" href="{u()}" aria-label="Terraclosia, accueil">{MARK}<span><b>Terraclosia</b><small>Clôtures · Aménagements extérieurs · Maçonnerie</small></span></a>
<nav class="nav" aria-label="Menu principal"><ul>
<li><a href="{u()}"{" aria-current=page" if cur == "accueil" else ""}>Accueil</a></li>
<li class="dd"><button type="button" aria-expanded="false" aria-controls="sous">Nos prestations{ico("bas")}</button><ul id="sous">{sub}</ul></li>
{rea}<li><a href="{u()}#deroulement">Déroulement</a></li><li><a href="{u()}#secteur">Secteur</a></li></ul></nav>
<a class="hdr-tel" href="tel:{TEL_INT}">{ico("tel")}<span>{TEL}</span></a>
<a class="btn hdr-cta" href="#devisForm">Demander un devis</a>
<button class="burger" type="button" aria-expanded="false" aria-controls="mnav"><span class="b-o">Menu</span><span class="b-f">Fermer</span></button>
</div>
<nav class="mnav" id="mnav" aria-label="Menu mobile" hidden><ul class="m-pres">{sub}</ul>
<ul class="m-lien"><li><a href="{u()}">Accueil</a></li>{rea}<li><a href="{u()}#deroulement">Déroulement</a></li><li><a href="{u()}#secteur">Secteur</a></li></ul>
<div class="m-act">{btn_devis("Demander un devis")}{btn_tel()}</div></nav></header>'''

def cartes(excl=None, h='h3'):
    o = ''
    for s in SERVICES:
        if s['slug'] == excl: continue
        o += (f'<li class="carte"><a href="{u(s["slug"]+"/")}"><span class="c-img">{img(s["carte"], s["alt"], "(min-width:1080px) 290px, (min-width:620px) 45vw, 92vw", pos=s["pos"])}</span>'
              f'<span class="c-ico">{ico(s["icone"])}</span><{h}>{s["nom"]}</{h}><p>{s["carte_txt"]}</p><span class="c-go">{ico("go")}</span></a></li>')
    return f'<ul class="cartes{" trois" if excl else ""}">{o}</ul>'

def faq(keys, h='Vos questions'):
    it = ''.join(f'<details><summary>{FAQ[k][0]}</summary><p>{FAQ[k][1]}</p></details>' for k in keys)
    return f'<section class="faq"><div class="wrap faq-in"><h2>{h}</h2><div class="faq-l">{it}</div></div></section>'

def devis(source, projet=None, photo='entree-piliers', pos='18% 60%', alt='Entrée de cour entre deux piliers en pierre claire'):
    opts = ''.join(f'<option{" selected" if projet == s["projet"] else ""}>{s["projet"]}</option>' for s in SERVICES)+'<option>Plusieurs prestations</option>'
    vide = '' if projet else '<option value="" selected disabled>À choisir</option>'
    prev = f' data-preview="{u("merci/")}"' if PREVIEW else ''
    note = '<p class="f-note f-prev">Aperçu du site : le formulaire n’envoie rien pour le moment.</p>' if PREVIEW else ''
    return f'''<section class="devis" id="devis"><div class="dv-photo">{img(photo, alt, "(min-width:1080px) 34vw, 100vw", pos=pos)}</div>
<div class="wrap dv-in"><div class="dv-txt"><h2>Un projet d’aménagement extérieur&nbsp;<em>?</em></h2>
<p>Dites-nous ce que vous voulez faire et où. Nous vous rappelons pour en parler et préparer votre devis gratuit.</p>
<ul class="dv-co"><li><a href="tel:{TEL_INT}">{ico("tel")}{TEL}</a></li><li>{ico("pin")}Saint-Dizier et alentours</li></ul></div>
<form class="form" id="devisForm" method="post" action="{u("contact.php")}" data-tel="{TEL}"{prev}>
<h3>Demandez votre devis gratuit</h3><p class="f-alert" role="alert" hidden></p>
<input type="hidden" name="source" value="{E(source)}"><p class="hp" aria-hidden="true"><label>Ne pas remplir<input name="website" tabindex="-1" autocomplete="off"></label></p>
<div class="f-2"><p><label for="f-nom">Nom</label><input id="f-nom" name="nom" autocomplete="family-name" required maxlength="80"></p>
<p><label for="f-pre">Prénom <i>facultatif</i></label><input id="f-pre" name="prenom" autocomplete="given-name" maxlength="80"></p>
<p><label for="f-tel">Téléphone</label><input id="f-tel" name="telephone" type="tel" inputmode="tel" autocomplete="tel" required maxlength="40"></p>
<p><label for="f-mail">E-mail <i>facultatif</i></label><input id="f-mail" name="email" type="email" autocomplete="email" maxlength="120"></p>
<p><label for="f-pro">Votre projet</label><select id="f-pro" name="projet" required>{vide}{opts}</select></p>
<p><label for="f-com">Commune <i>facultatif</i></label><input id="f-com" name="commune" autocomplete="address-level2" maxlength="80"></p></div>
<p><label for="f-msg">Votre message <i>facultatif</i></label><textarea id="f-msg" name="message" rows="3" maxlength="3000" placeholder="Longueur de clôture, surface de la cour, délai souhaité"></textarea></p>
<button class="btn" type="submit">Envoyer ma demande</button>
<p class="f-note">Vos coordonnées servent seulement à répondre à votre demande. <a href="{u("confidentialite/")}">En savoir plus</a></p>{note}</form></div></section>'''

def footer():
    pres = ''.join(f'<li><a href="{u(s["slug"]+"/")}">{s["nom"]}</a></li>' for s in SERVICES)
    return f'''<footer class="ftr"><div class="wrap ftr-in"><a class="logo" href="{u()}" aria-label="Terraclosia, accueil">{MARK}<span><b>Terraclosia</b><small>Clôtures · Aménagements extérieurs · Maçonnerie</small></span></a>
<div><h2>Nos prestations</h2><ul>{pres}</ul></div><div><h2>Le site</h2><ul><li><a href="{u()}">Accueil</a></li><li><a href="{u()}#deroulement">Déroulement</a></li><li><a href="{u()}#secteur">Secteur</a></li></ul></div>
<div><h2>Contact</h2><ul><li><a href="tel:{TEL_INT}">{TEL}</a></li><li><a href="#devisForm">Demander un devis</a></li><li>Saint-Dizier et alentours</li></ul></div></div>
<div class="wrap ftr-b"><span>© {datetime.date.today().year} Terraclosia</span><a href="{u("mentions-legales/")}">Mentions légales</a><a href="{u("confidentialite/")}">Confidentialité</a><span>Photos d’illustration</span></div></footer>
<div class="barre"><a href="tel:{TEL_INT}">{ico("tel")}Appeler</a><a href="#devisForm">Devis gratuit</a></div>'''

def page(path, title, desc, body, cur='', index=True, ld=None, ptype='page', service='', preload='', hasform=True, file=None):
    robots = 'noindex, nofollow' if PREVIEW else ('index, follow, max-image-preview:large' if index else 'noindex, follow')
    ctx = json.dumps({'page_type': ptype, 'service': service}, ensure_ascii=False)
    gtm = f"<script>(function(w,d,s,l,i){{w[l]=w[l]||[];w[l].push({{'gtm.start':new Date().getTime(),event:'gtm.js'}});var f=d.getElementsByTagName(s)[0],j=d.createElement(s);j.async=true;j.src='https://www.googletagmanager.com/gtm.js?id='+i;f.parentNode.insertBefore(j,f);}})(window,document,'script','dataLayer','{GTM_ID}');</script>" if GTM_ID and not PREVIEW else '<!-- Google Tag Manager : renseigner GTM_ID dans src/data.py -->'
    nos = f'<noscript><iframe src="https://www.googletagmanager.com/ns.html?id={GTM_ID}" height="0" width="0" style="display:none;visibility:hidden"></iframe></noscript>' if GTM_ID and not PREVIEW else ''
    lds = ''.join(f'<script type="application/ld+json">{json.dumps(x, ensure_ascii=False)}</script>' for x in ld or [])
    hd, ft = header(cur), footer()
    if not hasform: hd, ft = hd.replace('href="#devisForm"', f'href="{u()}#devisForm"'), ft.replace('href="#devisForm"', f'href="{u()}#devisForm"')
    t = f'''<!doctype html><html lang="fr"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">
<title>{E(title)}</title><meta name="description" content="{E(desc)}"><meta name="robots" content="{robots}"><link rel="canonical" href="{SITE}/{path}">
<script>window.dataLayer=window.dataLayer||[];dataLayer.push({ctx});</script>{gtm}
<meta property="og:type" content="website"><meta property="og:locale" content="fr_FR"><meta property="og:site_name" content="{BRAND}"><meta property="og:title" content="{E(title)}"><meta property="og:description" content="{E(desc)}"><meta property="og:url" content="{SITE}/{path}"><meta property="og:image" content="{SITE}/assets/img/og.jpg">
<meta name="theme-color" content="#1c1b19"><link rel="icon" href="{u("favicon.ico")}" sizes="32x32"><link rel="icon" href="{u("assets/logo/icone.svg")}" type="image/svg+xml"><link rel="apple-touch-icon" href="{u("assets/logo/icone-180.png")}">
<link rel="preload" href="{u("assets/fonts/commissioner.woff2")}" as="font" type="font/woff2" crossorigin>{preload}<link rel="stylesheet" href="{u("site.css")}?v={VER}">{lds}</head>
<body>{nos}{hd}<main id="contenu">{body}</main>{ft}<script src="{u("site.js")}?v={VER}" defer></script></body></html>'''
    f = f'{OUT}/{file or path+"index.html"}'; os.makedirs(os.path.dirname(f), exist_ok=True); open(f, 'w', encoding='utf-8').write(t)
    if index: PAGES.append(path)

ORG = {'@context': 'https://schema.org', '@type': 'HomeAndConstructionBusiness', '@id': f'{SITE}/#entreprise', 'name': BRAND, 'url': f'{SITE}/', 'telephone': TEL_INT,
       'image': f'{SITE}/assets/img/og.jpg', 'logo': f'{SITE}/assets/logo/icone-180.png', 'areaServed': [{'@type': 'City', 'name': c} for c in COMMUNES],
       'makesOffer': [{'@type': 'Offer', 'itemOffered': {'@type': 'Service', 'name': s['nom'], 'url': f'{SITE}/{s["slug"]}/'}} for s in SERVICES]}
ld_faq = lambda ks: {'@context': 'https://schema.org', '@type': 'FAQPage', 'mainEntity': [{'@type': 'Question', 'name': FAQ[k][0], 'acceptedAnswer': {'@type': 'Answer', 'text': FAQ[k][1]}} for k in ks]}
def pre(n, media=''):
    return f'<link rel="preload" as="image" imagesrcset="{srcset(n)}" imagesizes="100vw"{f" media={chr(34)}{media}{chr(34)}" if media else ""}>'

def choix():
    tabs = ''.join(f'<button type="button" role="tab" id="t-{c["k"]}" aria-controls="p-{c["k"]}"><b>{c["nom"]}</b><span>{c["txt"]}</span></button>' for c in CLOTURES)
    pans = ''.join(f'<figure role="tabpanel" id="p-{c["k"]}" aria-labelledby="t-{c["k"]}">{img(c["img"], c["alt"], "(min-width:900px) 720px, 94vw", pos=c["pos"])}<figcaption>{c["nom"]}</figcaption></figure>' for c in CLOTURES)
    return f'<div class="choix"><div class="ch-l" role="tablist" aria-label="Type de clôture" aria-orientation="vertical">{tabs}</div><div class="ch-p">{pans}</div></div>'

def realisations():
    if not REALISATIONS: return ''
    it = ''.join(f'<li>{img(n, a, "(min-width:900px) 380px, 80vw")}<span>{p}, {c}</span></li>' for n, a, p, c in REALISATIONS)
    return f'<section class="real" id="realisations"><div class="wrap"><h2>Quelques projets <em>en images</em></h2><ul class="real-l">{it}</ul></div></section>'

def accueil():
    hs = SIZES['hero']
    b = f'''<section class="hero"><picture><source media="(max-width:899px)" srcset="{srcset("hero-mobile")}" sizes="100vw"><img src="{u("assets/img/hero-1400.webp")}" srcset="{srcset("hero")}" sizes="100vw" width="1400" height="{round(1400*hs["r"])}" alt="Clôture grise à lames et allée pavée devant une maison contemporaine" fetchpriority="high"></picture>
<div class="wrap hero-in"><h1>Votre spécialiste de la pose de <em>clôtures</em></h1><p>Et de l’aménagement extérieur : cours, béton désactivé et maçonnerie, à <span class="nb">Saint-Dizier</span> et alentours.</p>
<div class="acts">{btn_devis()}{btn_tel()}</div></div></section>
<section class="pres" id="prestations"><div class="wrap"><div class="tete"><h2>Des aménagements extérieurs <em>durables et esthétiques</em></h2><p>De la limite du terrain jusqu’à la porte du garage, nous réalisons l’ensemble.</p></div>{cartes()}</div></section>
<section class="sf"><div class="wrap sf-in"><h2>Notre savoir-faire à votre service</h2><ul><li>{ico("soin",1.5)}Un travail de qualité</li><li>{ico("parole",1.5)}Un accompagnement personnalisé</li><li>{ico("feuille",1.5)}Des matériaux durables</li><li>{ico("pin",1.5)}Une intervention locale</li></ul></div></section>
<section class="clo"><div class="wrap"><div class="tete g"><h2>Quelle clôture <em>pour chez vous&nbsp;?</em></h2></div>{choix()}<p class="suite"><a class="lien" href="{u("pose-de-clotures/")}">Voir la pose de clôtures{ico("go")}</a></p></div></section>
<section class="bet"><div class="bet-fond">{img("beton-macro", "", "100vw")}</div><div class="wrap bet-in"><div class="bet-t"><h2>Béton désactivé : <em>le gravier sans les inconvénients du gravier</em></h2>
<p>La surface du béton est rincée avant de durcir. Les graviers apparaissent, mais restent pris dans le sol.</p>
<ul><li><b>Il accroche</b> sous le pied, même mouillé.</li><li><b>Il reste en place</b> quand vous roulez dessus.</li><li><b>Il prend la couleur</b> du gravier que vous choisissez.</li></ul>
<a class="lien" href="{u("beton-desactive/")}">Voir le béton désactivé{ico("go")}</a></div>
<figure>{img("beton-allee", "Grande cour en béton désactivé devant une maison en pierre", "(min-width:900px) 640px, 94vw", pos="50% 80%")}</figure></div></section>
<section class="ens"><div class="wrap ens-in"><figure>{img("ensemble", "Maison blanche avec clôture à lames, muret et cour", "(min-width:900px) 620px, 94vw", pos="50% 100%")}
<span class="rep r1">Clôture</span><span class="rep r2">Maçonnerie</span><span class="rep r3">Cour</span></figure>
<div><h2>Clôture, muret et cour dans <em>le même chantier</em></h2><p>Le muret porte la clôture, la cour s’arrête au pied du muret : ces travaux vont ensemble. Avec une seule entreprise, les niveaux et les finitions sont prévus dès le départ.</p>{btn_devis("Parler de mon projet")}</div></div></section>
{realisations()}
<section class="der" id="deroulement"><div class="wrap"><div class="tete g"><h2>Comment ça <em>se passe</em></h2></div><ol><li><h3>Vous nous appelez</h3><p>Ou vous remplissez le formulaire. Une photo du terrain aide déjà beaucoup.</p></li><li><h3>Nous venons mesurer</h3><p>Longueurs, niveaux, accès : nous regardons tout avec vous.</p></li><li><h3>Vous recevez le devis</h3><p>Il est écrit, détaillé et gratuit.</p></li><li><h3>Nous réalisons les travaux</h3><p>À la date fixée ensemble.</p></li></ol></div></section>
<section class="zon" id="secteur"><div class="wrap zon-in"><div><h2>Autour de <em>Saint-Dizier</em></h2><p>Nous intervenons en Haute-Marne, dans la Marne et dans la Meuse.</p><ul>{"".join(f"<li>{c}</li>" for c in COMMUNES)}</ul><p class="zon-p">Votre commune n’est pas dans la liste ? <a href="tel:{TEL_INT}">Appelez-nous</a>, nous vous dirons si nous pouvons nous déplacer.</p></div><figure>{rd("src/zone.svg")}<figcaption>Fond de carte : IGN, © OpenStreetMap</figcaption></figure></div></section>
{faq(FAQ_ACCUEIL)}{devis("Accueil")}'''
    page('', 'Terraclosia : clôtures, cours et maçonnerie à Saint-Dizier', 'Pose de clôtures, aménagement de cours, béton désactivé et maçonnerie extérieure à Saint-Dizier et alentours. Devis gratuit au 06 66 87 60 80.',
         b, 'accueil', ld=[ORG, ld_faq(FAQ_ACCUEIL)], ptype='accueil', preload=pre('hero-mobile', '(max-width:899px)')+pre('hero', '(min-width:900px)'))

def service(s):
    k = s['icone']; mil = ''
    if k == 'cloture': mil = f'<section class="clo"><div class="wrap"><div class="tete g"><h2>Quatre façons <em>de clôturer</em></h2></div>{choix()}</div></section>'
    if k == 'maconnerie':
        it = ''.join(f'<li>{img(n, a, "(min-width:900px) 400px, 94vw", pos=p)}<b>{t}</b></li>' for n, t, a, p in OUVRAGES)
        mil = f'<section class="ouv"><div class="wrap"><div class="tete g"><h2>Ce que nous <em>construisons</em></h2><p>Et aussi des seuils et de petits ouvrages extérieurs sur mesure.</p></div><ul>{it}</ul></div></section>'
    if k == 'cour': mil = f'''<section class="duo"><div class="wrap duo-in"><figure>{img("beton-allee", "Cour en béton désactivé devant deux garages noirs", "(min-width:900px) 640px, 94vw", pos="50% 80%")}</figure><div><h2>Et si votre cour était en <em>béton désactivé&nbsp;?</em></h2><p>Le gravier est apparent mais pris dans le béton : le sol accroche et rien ne se déplace sous les roues.</p><a class="lien" href="{u("beton-desactive/")}">Voir le béton désactivé{ico("go")}</a></div></div></section>'''
    if k == 'beton': mil = f'''<section class="duo inv"><div class="wrap duo-in"><figure>{img("beton-grain", "Surface d’un béton désactivé clair", "(min-width:900px) 640px, 94vw", pos="30% 60%")}</figure><div><h2>Pour <em>la cour, l’allée et les accès</em></h2><p>Partout où l’on marche et où l’on roule. Il accroche sous le pied, même mouillé, et sa couleur vient du gravier choisi.</p>{btn_devis("Parler de mon projet")}</div></div></section>'''
    pts = ''.join(f'<li><h3>{a}</h3><p>{b}</p></li>' for a, b in s['points'])
    b = f'''<section class="sh"><div class="wrap sh-in"><div><h1>{s["h1"]}</h1><p>{s["intro"]}</p><div class="acts">{btn_devis()}{btn_tel("btn-f")}</div></div>
<figure>{img(s["hero"], s["alt"] if s["hero"] == s["carte"] else s["nom"], "(min-width:900px) 720px, 94vw", eager=True, pos=s["hero_pos"])}</figure></div></section>
{mil}<section class="pts"><div class="wrap pts-in"><div><h2>{s["points_h"]}</h2><{"ol" if k == "beton" else "ul"}>{pts}</{"ol" if k == "beton" else "ul"}></div><figure>{img(s["points_img"], s["points_alt"], "(min-width:900px) 480px, 94vw", pos=s["points_pos"])}</figure></div></section>
{faq(s["faq"])}<section class="pres aut"><div class="wrap"><div class="tete g"><h2>Nos autres <em>prestations</em></h2></div>{cartes(s["slug"])}</div></section>{devis(s["nom"], s["projet"])}'''
    ld = [ORG, {'@context': 'https://schema.org', '@type': 'Service', 'name': s['nom'], 'description': s['desc'], 'provider': {'@id': f'{SITE}/#entreprise'}, 'areaServed': COMMUNES}, ld_faq(s['faq']),
          {'@context': 'https://schema.org', '@type': 'BreadcrumbList', 'itemListElement': [{'@type': 'ListItem', 'position': 1, 'name': 'Accueil', 'item': f'{SITE}/'}, {'@type': 'ListItem', 'position': 2, 'name': s['nom'], 'item': f'{SITE}/{s["slug"]}/'}]}]
    page(s['slug']+'/', s['titre'], s['desc'], b, s['slug'], ld=ld, ptype='prestation', service=s['nom'], preload=pre(s['hero']))

def simples():
    doc = lambda h, c: f'<section class="doc"><div class="wrap"><h1>{h}</h1>{c}</div></section>'
    page('merci/', 'Demande envoyée | Terraclosia', 'Votre demande a bien été transmise.', f'''<section class="doc merci"><div class="wrap"><h1>Merci, votre demande est <em>bien notée</em></h1><p>Nous vous rappelons pour parler de votre projet. Si c’est urgent, appelez-nous directement.</p><div class="acts">{btn_tel("")}<a class="btn btn-f" href="{u()}">Retour à l’accueil</a></div></div></section>
<script>(function(){{var q=new URLSearchParams(location.search);if(q.get('source')){{dataLayer.push({{event:'generate_lead',form_id:'devisForm',form_source:q.get('source'),service:q.get('projet')||''}});history.replaceState(null,'',location.pathname);}}}})();</script>''', index=False, ptype='merci', hasform=False)
    ac = '<span class="todo">à compléter</span>'
    cr = ''.join(f'<li>{d} : <a href="{l}" rel="noopener">{E(a)}, {s}</a></li>' for d, a, s, l in CREDITS)
    page('mentions-legales/', 'Mentions légales | Terraclosia', 'Éditeur, hébergeur et crédits du site Terraclosia.', doc('Mentions légales', f'''<h2>Éditeur du site</h2><p>Terraclosia<br>Forme juridique : {ac}<br>SIRET : {ac}<br>Adresse : {ac}<br>Téléphone : <a href="tel:{TEL_INT}">{TEL}</a><br>E-mail : {ac}<br>Responsable de la publication : {ac}</p>
<h2>Assurance professionnelle</h2><p>Assureur, numéro de contrat et zone couverte : {ac}</p><h2>Médiation de la consommation</h2><p>Médiateur : {ac}</p><h2>Hébergeur</h2><p>{ac}</p>
<h2>Photos et carte</h2><p>Les photos illustrent les prestations. Elles viennent de banques d’images libres de droits.</p><ul>{cr}</ul><p>Licence de l’allée en béton désactivé : <a href="https://creativecommons.org/licenses/by-sa/4.0/deed.fr" rel="noopener">CC BY-SA 4.0</a>. Carte : contours administratifs IGN (Licence Ouverte), lac et routes © contributeurs <a href="https://www.openstreetmap.org/copyright" rel="noopener">OpenStreetMap</a>.</p>'''), index=False, hasform=False)
    page('confidentialite/', 'Confidentialité | Terraclosia', 'Ce que nous faisons des informations envoyées avec le formulaire de devis.', doc('Confidentialité', f'''<h2>Les informations que vous envoyez</h2><p>Le formulaire de devis transmet votre nom, votre téléphone et votre projet, ainsi que le prénom, l’e-mail, la commune et le message si vous les remplissez.</p><h2>À quoi elles servent</h2><p>À vous rappeler et à préparer votre devis. Elles ne sont ni vendues ni transmises à d’autres entreprises.</p><h2>Combien de temps</h2><p>Trois ans au plus après notre dernier échange. Les documents d’un chantier réalisé sont gardés le temps prévu par la loi.</p><h2>Vos droits</h2><p>Vous pouvez demander à consulter, corriger ou effacer vos informations au <a href="tel:{TEL_INT}">{TEL}</a>. En cas de désaccord, vous pouvez saisir la <a href="https://www.cnil.fr/" rel="noopener">CNIL</a>.</p><h2>Cookies</h2><p>Ce site n’utilise pas de cookie de suivi.</p>'''), index=False, hasform=False)
    page('', 'Page introuvable | Terraclosia', 'Cette page n’existe pas ou a été déplacée.', f'<section class="doc"><div class="wrap"><h1>Cette page <em>n’existe pas</em></h1><p>Elle a peut-être été déplacée. Voici nos prestations.</p>{cartes()}</div></section>', index=False, hasform=False, file='404.html')

if os.path.isdir(OUT): shutil.rmtree(OUT)
os.makedirs(OUT); shutil.copytree(f'{R}/assets', f'{OUT}/assets', ignore=shutil.ignore_patterns('sizes.json', '.DS_Store'))
open(f'{OUT}/site.css', 'w').write(CSS); open(f'{OUT}/site.js', 'w').write(JS); shutil.copy(f'{R}/favicon.ico', OUT)
accueil(); [service(s) for s in SERVICES]; simples()
if PREVIEW: open(f'{OUT}/.nojekyll', 'w'); open(f'{OUT}/robots.txt', 'w').write('User-agent: *\nDisallow: /\n')
else:
    shutil.copy(f'{R}/src/contact.php', OUT); shutil.copy(f'{R}/src/htaccess', f'{OUT}/.htaccess')
    if os.path.exists(f'{R}/src/contact.config.php'): shutil.copy(f'{R}/src/contact.config.php', OUT)
    open(f'{OUT}/robots.txt', 'w').write(f'User-agent: *\nAllow: /\nSitemap: {DOMAIN}/sitemap.xml\n')
    open(f'{OUT}/sitemap.xml', 'w').write('<?xml version="1.0" encoding="UTF-8"?><urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">'+''.join(f'<url><loc>{DOMAIN}/{p}</loc><lastmod>{datetime.date.today()}</lastmod></url>' for p in PAGES)+'</urlset>')
print('aperçu' if PREVIEW else 'production', '->', OUT, len(PAGES), 'pages indexables')
