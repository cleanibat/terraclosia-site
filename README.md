# Terraclosia : site vitrine

Pose de clôtures, aménagement de cours, béton désactivé et maçonnerie, à Saint-Dizier et alentours. Site statique (HTML, CSS, JS) généré par `build.py` à partir de `src/data.py`.

- Aperçu (non indexé, formulaire simulé) : https://cleanibat.github.io/terraclosia-site/
- `python3 build.py --preview` écrit `docs/` (servi par GitHub Pages)
- `python3 build.py` écrit `dist/` (production : `contact.php`, `.htaccess`, sitemap)
- `tools/images.py` (photos), `tools/carte.py` (carte), `tools/logo.py` (logo) ne se relancent que si on change ces éléments. Les originaux sont dans `sources/`, hors dépôt.

## Parti pris
La maquette validée par le client est respectée : noir chaud, olive et crème, grand visuel de clôture, quatre prestations, bandeau savoir-faire, bloc de devis, même ordre. Logo redessiné en vectoriel (`assets/logo/`). Police Commissioner, hébergée sur le site.

Retiré de la maquette, car inventé ou non fourni : faux numéro et fausse adresse e-mail, « Avis clients », « À propos », galerie de chantiers. « Et terrasses » a été enlevé du béton désactivé, la terrasse n'étant pas une prestation.

## Pages
Accueil, `/pose-de-clotures/`, `/amenagement-de-cours/`, `/beton-desactive/`, `/maconnerie/`, `/merci/`, `/mentions-legales/`, `/confidentialite/`, 404.

## Reste à confirmer
1. **Zone** : la carte et la liste des communes sont provisoires, environ 25 km autour de Perthes et Saint-Dizier (Haute-Marne, Marne, Meuse). Changer `RAYON_KM` dans `tools/carte.py` et `COMMUNES` dans `src/data.py`.
2. **Photos de ses chantiers** : 4 images fournies par Kevin sur WhatsApp le 23/12/2026 sont en ligne depuis le 28/12 (béton désactivé, maçonnerie ; détail dans `SOURCES-PHOTOS.md`). Elles sont probablement générées par IA : à remplacer par de vraies photos de chantiers. Elles ne sont donc pas dans `REALISATIONS`, et la section « Nos réalisations » reste masquée tant qu'il n'y a pas de vraies photos. Remplir alors `REALISATIONS` dans `src/data.py` : la section et le lien du menu apparaissent.
3. **Types de clôture** : rigide, occultante, ajourée, pleine (repris de la maquette). Autres types à ajouter ?
4. **Cours** : quels revêtements pose-t-il en plus du béton désactivé ? Le site reste général, mais deux photos montrent des pavés.
5. **Déroulement** : visite sur place, puis devis écrit et gratuit. À valider.
6. **Mentions légales** : forme juridique, SIRET (en cours), adresse, e-mail, responsable de la publication, assurance (décennale si concerné), médiateur, hébergeur. Les champs « à compléter » doivent disparaître avant la mise en ligne.
7. **Téléphone** 06 66 87 60 80 : numéro à afficher en public ?
8. **E-mail** qui recevra les demandes, et e-mail à afficher ou non.
9. **Domaine** : `terraclosia.fr` est supposé dans `DOMAIN` (`src/data.py`), rien n'est acheté.

## Mise en ligne
1. Domaine et hébergement PHP, puis secrets du workflow `deploy-ssh.yml` (rien ne se déploie tout seul pour l'instant).
2. Copier `src/contact.config.example.php` en `contact.config.php` sur le serveur, à côté de `contact.php`, et le remplir. Ne jamais le mettre dans git. SPF et DKIM pour l'adresse d'envoi.
3. Tester avec `contact.php?test=1`, qui n'écrit qu'à l'adresse de test. Chaque demande est aussi gardée dans `leads_terraclosia.csv`, hors du dossier public.
4. Suivi Google Ads : `GTM_ID` dans `src/data.py`. Contenu du `dataLayer` : `page_type` et `service` sur chaque page, puis `generate_lead` (`form_id`, `form_source`, `service`) sur `/merci/`, une seule fois par envoi. Les clics `tel:` et l'envoi de `#devisForm` se suivent avec les déclencheurs natifs de GTM. Choisir un seul déclencheur pour la conversion du formulaire. Ajouter alors un bandeau de consentement et corriger la ligne « Cookies » de la page Confidentialité.
5. Search Console et sitemap.

## Vérifié le 21/12/2026
81 affichages (9 pages, 9 largeurs de 320 à 1700 px) sans débordement, liens et ancres, menu, choix de clôture au clavier, formulaire jusqu'à la page merci, aucune erreur de console. `contact.php` exécuté avec des envois simulés (valide, incomplet, e-mail faux, robot). L'envoi réel d'un e-mail reste à tester sur l'hébergement.
