# -*- coding: utf-8 -*-
"""Contenu et réglages du site Terraclosia."""
BRAND = 'Terraclosia'
DOMAIN = 'https://terraclosia.fr'                       # à confirmer, domaine pas encore acheté
PREVIEW_URL = 'https://cleanibat.github.io/terraclosia-site'
GTM_ID = ''                                             # ex. GTM-XXXXXXX
TEL, TEL_INT = '06 66 87 60 80', '+33666876080'
COMMUNES = ['Saint-Dizier', 'Perthes', 'Ancerville', 'Éclaron', 'Wassy', 'Montier-en-Der', 'Vitry-le-François',
            'Sermaize-les-Bains', 'Revigny-sur-Ornain', 'Bar-le-Duc']

# Photos des chantiers de Kevin : (nom dans assets/img, texte alternatif, prestation, commune).
# Vide = la section « Nos réalisations » et son lien de menu n'existent pas sur le site.
REALISATIONS = []

SERVICES = [
 dict(slug='pose-de-clotures', nom='Pose de clôtures', court='Clôtures', icone='cloture', carte='cloture-facade', pos='40% 60%',
      alt='Clôture à lames grises devant une maison contemporaine', carte_txt='Rigides, occultantes, pleines ou ajourées, adaptées à votre terrain.',
      titre='Pose de clôtures à Saint-Dizier | Terraclosia',
      desc='Pose de clôtures rigides, occultantes, pleines ou ajourées à Saint-Dizier et alentours. Devis gratuit, sur place ou par téléphone au 06 66 87 60 80.',
      h1='Pose de <em>clôtures</em> en tout genre', intro='Pour délimiter votre terrain ou vous protéger des regards, nous posons la clôture qui va avec votre maison.',
      hero='cloture-ajouree', hero_pos='75% 45%', projet='Pose de clôture',
      points_h='Avant la pose, on regarde avec vous',
      points=[('La limite de propriété', 'La clôture se pose chez vous, ou sur la limite si votre voisin est d’accord.'),
              ('Les règles de la mairie', 'Certaines communes fixent une hauteur, une couleur ou demandent une déclaration préalable.'),
              ('Le terrain', 'Une pente se rattrape par des paliers ou par un muret.'),
              ('Le sol', 'Il décide de la fixation : poteaux scellés ou platines sur un muret.')],
      points_img='ensemble', points_pos='30% 70%', points_alt='Clôture à lames sur un muret, devant une maison blanche',
      faq=['mairie', 'pente', 'muret']),
 dict(slug='amenagement-de-cours', nom='Aménagement de cours', court='Cours', icone='cour', carte='cour-large', pos='60% 70%',
      alt='Cour pavée claire devant une maison contemporaine', carte_txt='Des cours pratiques, nettes et durables, de l’entrée au garage.',
      titre='Aménagement de cours à Saint-Dizier | Terraclosia',
      desc='Création et aménagement de cours et d’accès à Saint-Dizier et alentours : sol, pentes, bordures. Devis gratuit au 06 66 87 60 80.',
      h1='Aménagement de <em>cours</em>', intro='Une cour où l’on se gare sans boue, où l’eau s’écoule et qui met la maison en valeur dès l’entrée.',
      hero='cour-retour', hero_pos='40% 70%', projet='Aménagement de cour',
      points_h='Ce qui fait une cour réussie',
      points=[('Le passage des voitures', 'La préparation du sol dépend de ce qui roule dessus.'),
              ('L’écoulement de l’eau', 'Les pentes sont prévues dès le départ pour éloigner l’eau de la maison.'),
              ('Les bordures', 'Elles tiennent le sol et dessinent la cour.'),
              ('La finition', 'Elle se choisit avec la façade, la clôture et les murets.')],
      points_img='cour-paves', points_pos='70% 80%', points_alt='Cour pavée grise menant à deux garages',
      faq=['voiture', 'eau', 'beton']),
 dict(slug='beton-desactive', nom='Béton désactivé', court='Béton désactivé', icone='beton', carte='beton-macro', pos='50% 50%',
      alt='Gros plan de béton désactivé, graviers apparents', carte_txt='Un sol au gravier apparent, résistant, pour vos accès et votre cour.',
      titre='Béton désactivé à Saint-Dizier : cours et allées | Terraclosia',
      desc='Cours, allées et accès en béton désactivé à Saint-Dizier et alentours. Gravier apparent, sol antidérapant. Devis gratuit au 06 66 87 60 80.',
      h1='Cours et allées en <em>béton désactivé</em>', intro='L’aspect du gravier, la solidité du béton : un sol antidérapant qui ne se déplace pas sous les roues.',
      hero='beton-allee', hero_pos='50% 90%', projet='Béton désactivé',
      points_h='Comment on obtient ce gravier apparent',
      points=[('Préparer', 'Nous mettons le sol à niveau et posons les coffrages.'),
              ('Couler', 'Le béton contient le gravier que vous avez choisi.'),
              ('Désactiver', 'Un produit empêche la surface de durcir, puis nous la rinçons.'),
              ('Laisser sécher', 'Le gravier est visible, pris dans le béton.')],
      points_img='beton-macro', points_pos='50% 50%', points_alt='Graviers ronds pris dans le ciment',
      faq=['beton', 'entretien', 'voiture']),
 dict(slug='maconnerie', nom='Maçonnerie', court='Maçonnerie', icone='maconnerie', carte='mur-pierre', pos='20% 50%',
      alt='Mur en pierre éclairé par le soleil', carte_txt='Murs, murets, seuils, piliers et petits ouvrages extérieurs sur mesure.',
      titre='Maçonnerie extérieure à Saint-Dizier | Terraclosia',
      desc='Murs, murets, piliers, seuils et petits ouvrages de maçonnerie extérieure à Saint-Dizier et alentours. Devis gratuit au 06 66 87 60 80.',
      h1='<em>Maçonnerie</em> extérieure', intro='Murs, murets, piliers et seuils : la partie solide de vos extérieurs, faite aux dimensions de votre terrain.',
      hero='mur-pierre', hero_pos='30% 50%', projet='Maçonnerie',
      points_h='Ce qui se décide avec vous',
      points=[('L’usage', 'Clôturer, retenir un peu de terre, porter un grillage ou marquer une entrée.'),
              ('Les fondations', 'Elles dépendent de la hauteur du mur et de la nature du sol.'),
              ('L’aspect', 'Pierre, brique ou enduit, en accord avec la maison.'),
              ('Le dessus du mur', 'Une couvertine ou un chaperon évite que l’eau entre dans la maçonnerie.')],
      points_img='mur-limite', points_pos='30% 80%', points_alt='Mur de clôture en pierre le long d’un terrain',
      faq=['muret', 'mairie', 'devis']),
]

CLOTURES = [
 dict(k='occultante', nom='Occultante', img='cloture-occultante', pos='50% 0%', alt='Clôture occultante gris anthracite sur un muret', txt='Pour ne plus être vu de la rue ou des voisins.'),
 dict(k='ajouree', nom='Ajourée', img='cloture-ajouree', pos='75% 45%', alt='Clôture ajourée à lames horizontales grises', txt='Elle délimite le terrain et laisse passer la lumière et le vent.'),
 dict(k='rigide', nom='Rigide', img='cloture-rigide', pos='85% 80%', alt='Panneau de clôture rigide vert et son poteau', txt='Des panneaux en treillis soudé, sobres et solides, pour les grandes longueurs.'),
 dict(k='pleine', nom='Pleine', img='cloture-pleine', pos='40% 45%', alt='Clôture pleine brune entre des piliers en brique', txt='Une séparation complète, qui se marie bien avec des piliers maçonnés.'),
]

OUVRAGES = [('muret', 'Murets', 'Muret en pierre avec couvertine', '40% 90%'), ('pilier', 'Piliers', 'Pilier d’entrée habillé de pierre claire', '20% 40%'),
            ('mur-briques', 'Murs', 'Pose de briques au mortier', '55% 55%')]

FAQ = {
 'devis': ('Le devis est-il gratuit ?', 'Oui. Décrivez votre projet par téléphone ou avec le formulaire, puis nous voyons ensemble ce qu’il faut mesurer sur place.'),
 'mairie': ('Faut-il une autorisation pour clôturer ?', 'Cela dépend de la commune. Certaines demandent une déclaration préalable et fixent la hauteur ou l’aspect. Un appel en mairie, au service urbanisme, donne la réponse.'),
 'pente': ('Mon terrain est en pente, est-ce un problème ?', 'Non. La clôture peut suivre la pente par paliers, ou se poser sur un muret qui rattrape le niveau.'),
 'muret': ('Peut-on poser une clôture sur un muret ?', 'Oui, sur un muret existant s’il est en bon état, ou sur un muret que nous montons pour l’occasion.'),
 'beton': ('C’est quoi, le béton désactivé ?', 'Un béton dont on rince la surface avant qu’elle durcisse. Le gravier devient visible et le sol accroche sous le pied, même mouillé.'),
 'voiture': ('Peut-on se garer sur une cour en béton désactivé ?', 'Oui, à condition de le prévoir dès le départ : la préparation du sol et l’épaisseur sont choisies selon les véhicules.'),
 'eau': ('Que devient l’eau de pluie ?', 'Nous prévoyons les pentes avant de commencer, pour que l’eau s’éloigne de la maison et ne stagne pas.'),
 'entretien': ('Comment entretenir un béton désactivé ?', 'Un balayage et un rinçage suffisent la plupart du temps. Un produit de protection peut limiter les taches et la mousse.'),
}
FAQ_ACCUEIL = ['devis', 'mairie', 'beton', 'muret', 'voiture']

# (nom de fichier, description, auteur, licence, lien)
CREDITS = [
 ('Maison, allée et clôture ajourée', 'Max Vakhtbovych', 'Pexels', 'https://www.pexels.com/photo/7031581/'),
 ('Cours et piliers d’entrée', 'Max Vakhtbovych', 'Pexels', 'https://www.pexels.com/photo/8134845/'),
 ('Clôture occultante', 'Jakub Pabis', 'Pexels', 'https://www.pexels.com/photo/19977933/'),
 ('Clôture pleine', 'Natalie Dmay', 'Pexels', 'https://www.pexels.com/photo/12191313/'),
 ('Clôture rigide', 'Jan van der Wolf', 'Pexels', 'https://www.pexels.com/photo/20182917/'),
 ('Maison blanche, muret et clôture', 'Molnár Tamás Photography', 'Pexels', 'https://www.pexels.com/photo/28927333/'),
 ('Cour pavée grise', 'Thomas P', 'Pexels', 'https://www.pexels.com/photo/24524484/'),
 ('Béton désactivé, gros plan', 'Monstera Production', 'Pexels', 'https://www.pexels.com/photo/7794421/'),
 ('Muret en pierre', 'Karen F', 'Pexels', 'https://www.pexels.com/photo/38297062/'),
 ('Mur en pierre le long d’un terrain', 'Lana Kravchenko', 'Pexels', 'https://www.pexels.com/photo/31300147/'),
 ('Pose de briques', 'Gowtham AGM', 'Pexels', 'https://www.pexels.com/photo/19688828/'),
 ('Mur en pierre', '高 长华', 'Pexels', 'https://www.pexels.com/photo/38137355/'),
 ('Allée en béton désactivé (recadrée, retouchée)', 'Deccon Concrete Restoration', 'CC BY-SA 4.0', 'https://commons.wikimedia.org/wiki/File:Exposed_Aggregate_Sealing_in_Macomb,_MI.jpg'),
]
