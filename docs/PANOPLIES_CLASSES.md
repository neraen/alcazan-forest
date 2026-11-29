# Panoplies de classe et styles de jeu

Conception pour Alcazan Forest, révisée le 25 novembre 2026. Le catalogue conserve ses **44 familles de niveaux**, avec des pièces moins uniformes, de la constitution sur les jambes et les pieds, et **trois orientations par classe**. Les huit nouvelles variantes spécialisées sont détaillées au niveau 30 ; leur extension aux autres paliers reste sélective. Ce document reste une proposition de contenu, sans modification du jeu.

## État du catalogue réel — 26 novembre 2026

Les exemples de familles ci-dessous restent le document de conception initial.
Le [lot effectivement importé](EQUIPEMENTS_LOT_001.md) utilise désormais des profils
par type d’arme et de protection, avec des écarts moins extrêmes entre caractéristique
principale et secondaire et de la chance sur certaines pièces. Les budgets par
emplacement et l’armure séparée restent valables ; la chance entre dans le budget
de caractéristiques. Les valeurs du catalogue et du manifeste révision 2 priment
sur les exemples théoriques ci-dessous pour les objets déjà créés.

## Budgets de caractéristiques et armure

Le budget des caractéristiques reste **la partie entière de (5 × niveau requis × coefficient de rareté)** : 60 points pour un set commun de niveau 30. Les six points initiaux du personnage sont exclus de cette base. Le budget appartient à l’ensemble des sept pièces, et non à chaque pièce.

**Règle validée le 25 novembre 2026 : l’armure possède une enveloppe séparée.** Le budget de 40 à 85 % finance les caractéristiques de classe et la constitution ; l’armure est ensuite calibrée pour la réduction visée. Cette séparation remplace la règle du premier document qui comptait ARM dans le même budget. Ce n’est pas une modification déjà appliquée au jeu.

La raison est numérique : avec la formule actuelle, 18 % de réduction demandent au moins 304 points d’armure. Un set commun de niveau 30 n’a que 60 points au total. Conserver un budget unique impose donc de viser ces réductions beaucoup plus tard, ou de revoir la conversion de l’armure. On ne peut pas simultanément promettre 60 points tout compris et 304 points d’armure.

| Rareté | Coefficient | Budget de caractéristiques au niveau 30 |
| --- | --- | --- |
| Commun | 40 % | 60 |
| Peu commun | 50 % | 75 |
| Rare | 60 % | 90 |
| Épique | 70 % | 105 |
| Légendaire | 85 % | 127 |

L’arrondi se fait vers le bas sur le total : 127 points pour le légendaire de niveau 30. Les répartitions internes redistribuent les restes sans perdre ni ajouter de point. Les colonnes **Budget** excluent désormais ARM ; les colonnes d’armure restent visibles à part.

## Constitution sur les petites pièces

Toutes les classes, y compris le sorcier, reçoivent un peu de constitution sur **les jambes et les pieds**. L’arme n’en reçoit pas dans ces propositions. La poitrine et parfois la tête complètent la réserve de vie selon le build.

| Pièce | Règle de conception |
| --- | --- |
| Arme | Caractéristiques offensives ou de soutien, zéro constitution dans ce lot |
| Jambes | Au moins +1 CONST dès le premier set ; viser environ 15 à 25 % de la pièce pour les classes légères, davantage pour un tank |
| Pieds | Au moins +1 CONST ; viser environ 15 à 30 % de la pièce pour les classes légères, davantage sur un build endurant |
| Corps | Constitution plus présente ; principal support de l’armure |
| Tête | Petite contribution possible à la constitution selon la famille |
| Cou | Caractéristiques du build ; pas de constitution systématique |
| Main secondaire | Renforce l’identité du build et peut porter de l’armure, sans lui inventer de mécanique supplémentaire |

Ces fourchettes guident les pièces de budget suffisant ; elles ne remplacent pas les valeurs entières. Au niveau 5, jambes et pieds peuvent ne recevoir que +1 CONST chacun. Ces deux points sont **prélevés sur le budget**, jamais ajoutés gratuitement. Sur le set sorcier commun de niveau 30 ci-dessous, les jambes apportent +3 CONST et les pieds +2 CONST.

## Cibles de réduction par classe

Pour les attaques utilisant `computeDamageWithArmor`, la formule actuelle est : **réduction = 40 % × (1 − 2,2^(−ARM / 400))**. L’armure augmente la réduction avec un rendement décroissant. Le tableau convertit les fourchettes demandées en armure entière en restant à l’intérieur des bornes.

| Classe | Réduction visée | Armure entière du set | Réduction réelle aux bornes |
| --- | --- | --- | --- |
| Sorcier | 5 à 7 % | 68 à 97 | 5,02 à 6,96 % |
| Archer | 8 à 13 % | 114 à 199 | 8,05 à 12,98 % |
| Moine | 8 à 13 % | 114 à 199 | 8,05 à 12,98 % |
| Guerrier | 18 à 26 % | 304 à 532 | 18,03 à 25,98 % |

Ces cibles mesurent **la contribution du set complet seul**, sans autre source d’armure. Elles ne sont pas des plafonds de classe : d’autres sources et les mélanges de pièces peuvent produire un total différent. On additionne d’abord les points d’armure, puis on applique une seule fois la formule ; on n’additionne pas les pourcentages des pièces.

### Limite du combat actuel

En PvP, cette conversion est exploitable directement. Les ripostes des monstres utilisent actuellement une soustraction de **0,2 × ARM** aux dégâts bruts, avec un plancher à zéro ; les ripostes de boss ont aussi leur propre calcul. Un même set ne procure donc pas un pourcentage universel dans tous les combats.

Par exemple, 304 ARM enlèvent environ 61 dégâts à une riposte de monstre : contre une petite créature, cela annule sa riposte au lieu de la réduire de 18 %. **Les enveloppes d’armure proposées ici ne doivent pas être injectées telles quelles à bas niveau dans le PvE actuel.** Pour porter les fourchettes souhaitées dans tous les combats, il faudra concevoir puis valider une règle de réduction cohérente entre les modes. Ce document ne change aucune formule, et préserve en particulier le −20 des sorts.

## Paliers et budgets

| Niveau | Commun | Peu commun | Rare | Épique | Légendaire |
| --- | --- | --- | --- | --- | --- |
| 5 | 10 | 12 | 15 | 17 | 21 |
| 10 | 20 | 25 | 30 | 35 | 42 |
| 20 | 40 | 50 | 60 | 70 | 85 |
| 30 | 60 | 75 | 90 | 105 | 127 |
| 50 | 100 | 125 | 150 | 175 | 212 |
| 75 | 150 | 187 | 225 | 262 | 318 |
| 100 | 200 | 250 | 300 | 350 | 425 |
| 125 | 250 | 312 | 375 | 437 | 531 |
| 150 | 300 | 375 | 450 | 525 | 637 |
| 175 | 350 | 437 | 525 | 612 | 743 |
| 200 | 400 | 500 | 600 | 700 | 850 |

Les premiers sets complets arrivent au niveau 5. Les niveaux 5 et 10 restent polyvalents pour l’apprentissage ; les orientations spécialisées deviennent un choix de contenu à partir du niveau 20. Elles sont détaillées ici au niveau 30 pour comparer les builds à budget égal. Un set de niveau 1 à 40 % ne dispose que de deux points : les tenues d’initiation existantes devront être traitées séparément avant adoption de ce barème.

## Répartition moins uniforme

Le total du set est strict ; ses ratios ne sont pas tous des multiples de dix. Chaque pièce est écrite avec des valeurs entières adaptées à son rôle. Une arme peut viser 66/34, une autre 67/33 ; les jambes gardent de la constitution au lieu de répéter la répartition de l’arme. Ces variantes sont fixes dans le catalogue, pas tirées au hasard à chaque obtention.

Les sept enveloppes par emplacement servent de repères communs : arme 25 %, corps 20 %, jambes 15 %, tête 10 %, pieds 10 %, cou 10 %, main secondaire 10 %. Cela garde les pièces comparables et évite de dépasser le budget du palier simplement en prenant l’emplacement surfinancé de chaque famille. C’est **à l’intérieur de ces enveloppes** que les caractéristiques varient.

| Exemple de pièce | Valeurs de caractéristiques | Lecture |
| --- | --- | --- |
| Arme offensive de 50 points | 33 principale, 17 secondaire | 66/34 |
| Autre arme de 50 points | 34 principale, 16 secondaire | 68/32 |
| Arme de 100 points | 67 principale, 33 secondaire | 67/33 |
| Jambes légères de 15 points | 8 principale, 4 secondaire, 3 constitution | 53,3/26,7/20 |
| Bottes légères de 10 points | 5 principale, 3 secondaire, 2 constitution | 50/30/20 |

Ces exemples illustrent les ratios autorisés, pas des bonus supplémentaires. Une légère variation de ratio sert un choix de jeu ; elle ne justifie pas à elle seule une nouvelle famille. La constitution, l’armure et la répartition principale/secondaire doivent produire un compromis perceptible.

## Orientations de build

### Archer

| Orientation | DEX en % du budget | FOR en % du budget | CONST en % du budget | Cible d’armure en réduction |
| --- | --- | --- | --- | --- |
| Pisteur polyvalent | 55 | 29 | 16 | 9.5 à 11 % |
| Tireur de rupture | 73 | 14 | 13 | 8 à 9.5 % |
| Guetteur endurant | 43 | 34 | 23 | 11.5 à 13 % |

**Pisteur polyvalent — Panoplie des Roseaux.** Les tirs restent le cœur du build, avec assez de force pour améliorer leur régularité.

**Tireur de rupture — Panoplie de la Flèche Unique.** Un plafond de tir élevé, mais une borne basse plus faible et moins de vie. Cherche une grosse frappe ; ne garantit ni critique ni élimination en un coup.

**Guetteur endurant — Panoplie du Guetteur Patient.** Un tir moins explosif, plus de régularité et de survie pour durer.

### Guerrier

| Orientation | FOR en % du budget | DEX en % du budget | CONST en % du budget | Cible d’armure en réduction |
| --- | --- | --- | --- | --- |
| Combattant polyvalent | 50 | 29 | 21 | 21 à 23 % |
| Briseur offensif | 79 | 10 | 11 | 18 à 19.5 % |
| Gardien tank | 30 | 24 | 46 | 24.5 à 26 % |

**Combattant polyvalent — Panoplie de la Veille Rouge.** Un compromis entre le plafond des coups, leur régularité et la capacité à rester au contact.

**Briseur offensif — Panoplie du Coup Décisif.** Le build « one shot » : beaucoup de force, très peu de dextérité et une constitution réduite. Des coups potentiellement très forts, mais aucun one shot garanti ; les mauvais tirages et les représailles font partie du risque.

**Gardien tank — Panoplie du Rempart Inébranlable.** Une grande réserve de vie et la meilleure armure de la classe. Sa force plus basse ralentit ses éliminations. Le set ne crée pas de taunt ni de protection automatique des alliés.

### Sorcier

| Orientation | INT en % du budget | CONC en % du budget | CONST en % du budget | Cible d’armure en réduction |
| --- | --- | --- | --- | --- |
| Arcaniste polyvalent | 59 | 27 | 14 | 5.7 à 6.4 % |
| Mage de rupture | 79 | 10 | 11 | 5 à 5.7 % |
| Mage de maîtrise | 36 | 46 | 18 | 6.4 à 7 % |

**Arcaniste polyvalent — Panoplie du Feu Follet.** Une intelligence dominante, de la concentration et une petite réserve de constitution.

**Mage de rupture — Panoplie du Brasier Instable.** Recherche le plus haut plafond magique et accepte une magie irrégulière. Son armure et sa vie sont les plus faibles des trois orientations.

**Mage de maîtrise — Panoplie de la Flamme Mesurée.** Sacrifie du plafond de dégâts pour la concentration et la survie. La concentration peut atteindre la plage de vingt points prévue par la formule ; elle ne supprime jamais cette variation.

### Moine

| Orientation | CONC en % du budget | INT en % du budget | CONST en % du budget | Cible d’armure en réduction |
| --- | --- | --- | --- | --- |
| Voyageur polyvalent | 47 | 31 | 22 | 9.5 à 11 % |
| Moine de frappe | 23 | 63 | 14 | 8 à 9.5 % |
| Soutien endurant | 67 | 11 | 22 | 11.5 à 13 % |

**Voyageur polyvalent — Panoplie de la Source Claire.** Un compromis concentration, intelligence et constitution, adapté à une pratique mixte.

**Moine de frappe — Panoplie du Poing de l’Aube.** L’intelligence devient dominante pour renforcer Frappe céleste. Le moine perd de la concentration et de la réserve de vie par rapport à son orientation polyvalente.

**Soutien endurant — Panoplie du Souffle Protecteur.** Privilégie la concentration et la protection. Sa faible intelligence réduit le plafond de Frappe céleste. Les soins exacts dépendent des coefficients de chaque sort ; aucun effet de soin supplémentaire n’est inventé.

Les proportions du tableau sont des repères de set. Les familles polyvalentes les décalent de quelques points entre principale et secondaire, sans toucher au budget ni effacer le rôle du build. Les exemples chiffrés ci-dessous font foi pour leurs pièces.

### Comparaison du guerrier au niveau 30

Les trois sets rares ci-dessous coûtent chacun **90 points de caractéristiques**. Les plafonds de vie supplémentaires sont indicatifs à +5 PV par point de constitution, une fois le recalcul d’équipement correctement assuré. Les dégâts réels demandent les caractéristiques du personnage et son sort.

| Build | FOR | DEX | CONST | Budget | PV liés à CONST | ARM séparée | Réduction de référence |
| --- | --- | --- | --- | --- | --- | --- | --- |
| Combattant polyvalent | 45 | 26 | 19 | 90 | 95 | 392 | 21,53 % |
| Briseur offensif | 71 | 9 | 10 | 90 | 50 | 312 | 18,37 % |
| Gardien tank | 27 | 22 | 41 | 90 | 205 | 494 | 24,89 % |

Le briseur n’obtient pas la survie du tank en plus de son attaque. Le tank ne gagne ni gros plafond de dégâts ni capacité de forcer une cible à l’attaquer simplement en portant sa tenue. Le terme « one shot » décrit une intention de build, jamais une promesse de résultat.

## Catalogue des familles polyvalentes

Les noms et les silhouettes du premier catalogue sont conservés. Les valeurs de constitution et l’enveloppe d’armure sont révisées. Les tableaux donnent les **sets communs** ; les autres raretés utilisent leur budget et la même intention de famille. Le calcul d’armure suit les repères d’étalonnage définis plus bas, avec une enveloppe d’armure séparée du budget de caractéristiques.

### Archer

Cuir souple, étoffes vertes et brunes, attaches de bois. Les paliers élevés ajoutent des pièces métalliques fines et des motifs de feuillage, tout en gardant une silhouette mobile.

| Niveau | Panoplie | DEX | FOR | CONST | Budget | ARM séparée | Réduction |
| --- | --- | --- | --- | --- | --- | --- | --- |
| 5 | Panoplie de la Lisière | 5 | 3 | 2 | 10 | 138 | 9,53 % |
| 10 | Panoplie des Taillis | 12 | 5 | 3 | 20 | 138 | 9,53 % |
| 20 | Panoplie du Pisteur | 22 | 12 | 6 | 40 | 139 | 9,59 % |
| 30 | Panoplie des Roseaux | 33 | 17 | 10 | 60 | 140 | 9,65 % |
| 50 | Panoplie du Veilleur des Cimes | 58 | 26 | 16 | 100 | 141 | 9,71 % |
| 75 | Panoplie de la Longue Traque | 80 | 46 | 24 | 150 | 143 | 9,83 % |
| 100 | Panoplie du Vent Gris | 112 | 56 | 32 | 200 | 146 | 10,00 % |
| 125 | Panoplie des Branches d’Argent | 130 | 80 | 40 | 250 | 148 | 10,12 % |
| 150 | Panoplie de la Canopée Noire | 171 | 81 | 48 | 300 | 150 | 10,24 % |
| 175 | Panoplie de l’Horizon Vert | 189 | 105 | 56 | 350 | 152 | 10,36 % |
| 200 | Panoplie du Dernier Horizon | 220 | 116 | 64 | 400 | 154 | 10,47 % |

### Guerrier

Fer mat, cuir épais et tissu ocre. Les pièces gagnent progressivement des plaques superposées, puis des gravures de serment. La rareté améliore la finition ; elle ne transforme pas chaque tenue en armure dorée.

| Niveau | Panoplie | FOR | DEX | CONST | Budget | ARM séparée | Réduction |
| --- | --- | --- | --- | --- | --- | --- | --- |
| 5 | Panoplie de la Première Garde | 5 | 3 | 2 | 10 | 378 | 21,01 % |
| 10 | Panoplie du Fer Battu | 11 | 5 | 4 | 20 | 379 | 21,05 % |
| 20 | Panoplie du Rempart | 20 | 12 | 8 | 40 | 380 | 21,09 % |
| 30 | Panoplie de la Veille Rouge | 30 | 17 | 13 | 60 | 382 | 21,16 % |
| 50 | Panoplie du Gardien de Porte | 53 | 26 | 21 | 100 | 386 | 21,31 % |
| 75 | Panoplie du Bastion | 72 | 47 | 31 | 150 | 390 | 21,46 % |
| 100 | Panoplie de la Garde de Fer | 102 | 56 | 42 | 200 | 395 | 21,64 % |
| 125 | Panoplie du Rempart d’Argent | 118 | 80 | 52 | 250 | 399 | 21,78 % |
| 150 | Panoplie du Siège Noir | 156 | 81 | 63 | 300 | 404 | 21,96 % |
| 175 | Panoplie du Serment Inflexible | 172 | 105 | 73 | 350 | 409 | 22,14 % |
| 200 | Panoplie de l’Ultime Rempart | 200 | 116 | 84 | 400 | 414 | 22,31 % |

### Sorcier

Tissus sombres, coutures cuivrées, bois noirci et petits réceptacles de verre. Les motifs de braises deviennent plus élaborés avec le niveau. Les noms de feu décrivent l’apparence, sans imposer de dégâts élémentaires supplémentaires.

| Niveau | Panoplie | INT | CONC | CONST | Budget | ARM séparée | Réduction |
| --- | --- | --- | --- | --- | --- | --- | --- |
| 5 | Panoplie des Premières Braises | 5 | 3 | 2 | 10 | 78 | 5,70 % |
| 10 | Panoplie du Charbon Vif | 12 | 5 | 3 | 20 | 78 | 5,70 % |
| 20 | Panoplie de l’Étincelle Savante | 23 | 11 | 6 | 40 | 79 | 5,77 % |
| 30 | Panoplie du Feu Follet | 36 | 16 | 8 | 60 | 79 | 5,77 % |
| 50 | Panoplie des Cendres Bleues | 62 | 24 | 14 | 100 | 80 | 5,84 % |
| 75 | Panoplie du Cercle Ardent | 86 | 43 | 21 | 150 | 80 | 5,84 % |
| 100 | Panoplie du Verre de Feu | 120 | 52 | 28 | 200 | 81 | 5,90 % |
| 125 | Panoplie de la Flamme d’Argent | 140 | 75 | 35 | 250 | 82 | 5,97 % |
| 150 | Panoplie du Brasier Noir | 183 | 75 | 42 | 300 | 83 | 6,04 % |
| 175 | Panoplie du Soleil Captif | 203 | 98 | 49 | 350 | 84 | 6,10 % |
| 200 | Panoplie de l’Aube Incandescente | 236 | 108 | 56 | 400 | 85 | 6,17 % |

### Moine

Lin, cordes tressées, bois poli et petites protections discrètes. Les couleurs vont du sable au blanc cassé, avec des accents gris ou bleu pâle. Le haut niveau reste sobre et reconnaissable.

| Niveau | Panoplie | CONC | INT | CONST | Budget | ARM séparée | Réduction |
| --- | --- | --- | --- | --- | --- | --- | --- |
| 5 | Panoplie du Souffle Calme | 5 | 3 | 2 | 10 | 138 | 9,53 % |
| 10 | Panoplie du Pas Paisible | 10 | 6 | 4 | 20 | 138 | 9,53 % |
| 20 | Panoplie de la Main Ouverte | 18 | 13 | 9 | 40 | 139 | 9,59 % |
| 30 | Panoplie de la Source Claire | 28 | 19 | 13 | 60 | 140 | 9,65 % |
| 50 | Panoplie du Jardin Intérieur | 50 | 28 | 22 | 100 | 141 | 9,71 % |
| 75 | Panoplie du Souffle Profond | 68 | 49 | 33 | 150 | 143 | 9,83 % |
| 100 | Panoplie du Lotus Gris | 96 | 60 | 44 | 200 | 146 | 10,00 % |
| 125 | Panoplie de la Paume d’Argent | 110 | 85 | 55 | 250 | 148 | 10,12 % |
| 150 | Panoplie du Silence des Cimes | 147 | 87 | 66 | 300 | 150 | 10,24 % |
| 175 | Panoplie du Souffle Éternel | 161 | 112 | 77 | 350 | 152 | 10,36 % |
| 200 | Panoplie de la Dernière Aurore | 188 | 124 | 88 | 400 | 154 | 10,47 % |

## Douze sets détaillés au niveau 30

Chaque tableau décrit une variante **rare**, donc 90 points de caractéristiques, et son armure séparée. Les deux dernières colonnes ne s’additionnent pas : ARM relève de l’enveloppe défensive séparée. Chaque set possède sept pièces, de la constitution aux jambes et aux pieds, et aucune constitution sur son arme.

### Archer pisteur polyvalent

| Pièce | DEX | FOR | CONST | Budget pièce | ARM séparée |
| --- | --- | --- | --- | --- | --- |
| Arc des Roseaux | 17 | 6 | 0 | 23 | 0 |
| Veste des Roseaux | 9 | 5 | 4 | 18 | 56 |
| Pantalon des Roseaux | 6 | 3 | 4 | 13 | 28 |
| Capuchon des Roseaux | 4 | 3 | 2 | 9 | 20 |
| Bottes des Roseaux | 3 | 3 | 3 | 9 | 17 |
| Pendentif des Roseaux | 6 | 3 | 0 | 9 | 0 |
| Carquois des Roseaux | 5 | 3 | 1 | 9 | 23 |
| **Set complet** | 50 | 26 | 14 | 90 | 144 |

Réduction de référence : **9,88 %**. Les tirs restent le cœur du build, avec assez de force pour améliorer leur régularité.

### Archer tireur de rupture

| Pièce | DEX | FOR | CONST | Budget pièce | ARM séparée |
| --- | --- | --- | --- | --- | --- |
| Arc de la Flèche Unique | 21 | 2 | 0 | 23 | 0 |
| Veste de la Flèche Unique | 12 | 3 | 3 | 18 | 46 |
| Pantalon de la Flèche Unique | 8 | 1 | 4 | 13 | 23 |
| Capuchon de la Flèche Unique | 5 | 2 | 2 | 9 | 17 |
| Bottes de la Flèche Unique | 5 | 1 | 3 | 9 | 14 |
| Pendentif de la Flèche Unique | 8 | 1 | 0 | 9 | 0 |
| Carquois de la Flèche Unique | 7 | 2 | 0 | 9 | 19 |
| **Set complet** | 66 | 12 | 12 | 90 | 119 |

Réduction de référence : **8,36 %**. Un plafond de tir élevé, mais une borne basse plus faible et moins de vie. Cherche une grosse frappe ; ne garantit ni critique ni élimination en un coup.

### Archer guetteur endurant

| Pièce | DEX | FOR | CONST | Budget pièce | ARM séparée |
| --- | --- | --- | --- | --- | --- |
| Arc du Guetteur Patient | 15 | 8 | 0 | 23 | 0 |
| Veste du Guetteur Patient | 6 | 6 | 6 | 18 | 70 |
| Pantalon du Guetteur Patient | 4 | 3 | 6 | 13 | 34 |
| Capuchon du Guetteur Patient | 3 | 3 | 3 | 9 | 25 |
| Bottes du Guetteur Patient | 2 | 2 | 5 | 9 | 21 |
| Pendentif du Guetteur Patient | 5 | 4 | 0 | 9 | 0 |
| Carquois du Guetteur Patient | 4 | 4 | 1 | 9 | 29 |
| **Set complet** | 39 | 30 | 21 | 90 | 179 |

Réduction de référence : **11,89 %**. Un tir moins explosif, plus de régularité et de survie pour durer.

### Guerrier combattant polyvalent

| Pièce | FOR | DEX | CONST | Budget pièce | ARM séparée |
| --- | --- | --- | --- | --- | --- |
| Épée de la Veille Rouge | 16 | 7 | 0 | 23 | 0 |
| Cuirasse de la Veille Rouge | 8 | 5 | 5 | 18 | 153 |
| Grèves de la Veille Rouge | 4 | 3 | 6 | 13 | 74 |
| Heaume de la Veille Rouge | 4 | 3 | 2 | 9 | 55 |
| Solerets de la Veille Rouge | 2 | 2 | 5 | 9 | 47 |
| Médaillon de la Veille Rouge | 6 | 3 | 0 | 9 | 0 |
| Bouclier de la Veille Rouge | 5 | 3 | 1 | 9 | 63 |
| **Set complet** | 45 | 26 | 19 | 90 | 392 |

Réduction de référence : **21,53 %**. Un compromis entre le plafond des coups, leur régularité et la capacité à rester au contact.

### Guerrier briseur offensif

| Pièce | FOR | DEX | CONST | Budget pièce | ARM séparée |
| --- | --- | --- | --- | --- | --- |
| Épée du Coup Décisif | 22 | 1 | 0 | 23 | 0 |
| Cuirasse du Coup Décisif | 12 | 3 | 3 | 18 | 122 |
| Grèves du Coup Décisif | 9 | 1 | 3 | 13 | 59 |
| Heaume du Coup Décisif | 7 | 1 | 1 | 9 | 44 |
| Solerets du Coup Décisif | 5 | 1 | 3 | 9 | 37 |
| Médaillon du Coup Décisif | 8 | 1 | 0 | 9 | 0 |
| Bouclier du Coup Décisif | 8 | 1 | 0 | 9 | 50 |
| **Set complet** | 71 | 9 | 10 | 90 | 312 |

Réduction de référence : **18,37 %**. Le build « one shot » : beaucoup de force, très peu de dextérité et une constitution réduite. Des coups potentiellement très forts, mais aucun one shot garanti ; les mauvais tirages et les représailles font partie du risque.

### Guerrier gardien tank

| Pièce | FOR | DEX | CONST | Budget pièce | ARM séparée |
| --- | --- | --- | --- | --- | --- |
| Épée du Rempart Inébranlable | 14 | 9 | 0 | 23 | 0 |
| Cuirasse du Rempart Inébranlable | 3 | 3 | 12 | 18 | 193 |
| Grèves du Rempart Inébranlable | 0 | 0 | 13 | 13 | 94 |
| Heaume du Rempart Inébranlable | 1 | 2 | 6 | 9 | 69 |
| Solerets du Rempart Inébranlable | 0 | 0 | 9 | 9 | 59 |
| Médaillon du Rempart Inébranlable | 5 | 4 | 0 | 9 | 0 |
| Bouclier du Rempart Inébranlable | 4 | 4 | 1 | 9 | 79 |
| **Set complet** | 27 | 22 | 41 | 90 | 494 |

Réduction de référence : **24,89 %**. Une grande réserve de vie et la meilleure armure de la classe. Sa force plus basse ralentit ses éliminations. Le set ne crée pas de taunt ni de protection automatique des alliés.

### Sorcier arcaniste polyvalent

| Pièce | INT | CONC | CONST | Budget pièce | ARM séparée |
| --- | --- | --- | --- | --- | --- |
| Bâton du Feu Follet | 18 | 5 | 0 | 23 | 0 |
| Robe du Feu Follet | 9 | 5 | 4 | 18 | 32 |
| Chausses du Feu Follet | 6 | 3 | 4 | 13 | 15 |
| Chaperon du Feu Follet | 4 | 3 | 2 | 9 | 11 |
| Bottines du Feu Follet | 4 | 2 | 3 | 9 | 10 |
| Amulette du Feu Follet | 6 | 3 | 0 | 9 | 0 |
| Grimoire du Feu Follet | 6 | 3 | 0 | 9 | 13 |
| **Set complet** | 53 | 24 | 13 | 90 | 81 |

Réduction de référence : **5,90 %**. Une intelligence dominante, de la concentration et une petite réserve de constitution.

### Sorcier mage de rupture

| Pièce | INT | CONC | CONST | Budget pièce | ARM séparée |
| --- | --- | --- | --- | --- | --- |
| Bâton du Brasier Instable | 22 | 1 | 0 | 23 | 0 |
| Robe du Brasier Instable | 12 | 3 | 3 | 18 | 27 |
| Chausses du Brasier Instable | 9 | 1 | 3 | 13 | 13 |
| Chaperon du Brasier Instable | 7 | 1 | 1 | 9 | 10 |
| Bottines du Brasier Instable | 5 | 1 | 3 | 9 | 9 |
| Amulette du Brasier Instable | 8 | 1 | 0 | 9 | 0 |
| Grimoire du Brasier Instable | 8 | 1 | 0 | 9 | 11 |
| **Set complet** | 71 | 9 | 10 | 90 | 70 |

Réduction de référence : **5,16 %**. Recherche le plus haut plafond magique et accepte une magie irrégulière. Son armure et sa vie sont les plus faibles des trois orientations.

### Sorcier mage de maîtrise

| Pièce | INT | CONC | CONST | Budget pièce | ARM séparée |
| --- | --- | --- | --- | --- | --- |
| Bâton de la Flamme Mesurée | 12 | 11 | 0 | 23 | 0 |
| Robe de la Flamme Mesurée | 5 | 8 | 5 | 18 | 35 |
| Chausses de la Flamme Mesurée | 3 | 5 | 5 | 13 | 17 |
| Chaperon de la Flamme Mesurée | 3 | 4 | 2 | 9 | 13 |
| Bottines de la Flamme Mesurée | 2 | 3 | 4 | 9 | 11 |
| Amulette de la Flamme Mesurée | 4 | 5 | 0 | 9 | 0 |
| Grimoire de la Flamme Mesurée | 4 | 5 | 0 | 9 | 15 |
| **Set complet** | 33 | 41 | 16 | 90 | 91 |

Réduction de référence : **6,57 %**. Sacrifie du plafond de dégâts pour la concentration et la survie. La concentration peut atteindre la plage de vingt points prévue par la formule ; elle ne supprime jamais cette variation.

### Moine voyageur polyvalent

| Pièce | CONC | INT | CONST | Budget pièce | ARM séparée |
| --- | --- | --- | --- | --- | --- |
| Bâton de la Source Claire | 16 | 7 | 0 | 23 | 0 |
| Tunique de la Source Claire | 6 | 6 | 6 | 18 | 56 |
| Pantalon de la Source Claire | 4 | 3 | 6 | 13 | 28 |
| Capuche de la Source Claire | 3 | 3 | 3 | 9 | 20 |
| Sandales de la Source Claire | 2 | 2 | 5 | 9 | 17 |
| Collier de la Source Claire | 6 | 3 | 0 | 9 | 0 |
| Chapelet de la Source Claire | 5 | 4 | 0 | 9 | 23 |
| **Set complet** | 42 | 28 | 20 | 90 | 144 |

Réduction de référence : **9,88 %**. Un compromis concentration, intelligence et constitution, adapté à une pratique mixte.

### Moine moine de frappe

| Pièce | CONC | INT | CONST | Budget pièce | ARM séparée |
| --- | --- | --- | --- | --- | --- |
| Bâton du Poing de l’Aube | 8 | 15 | 0 | 23 | 0 |
| Tunique du Poing de l’Aube | 3 | 12 | 3 | 18 | 46 |
| Pantalon du Poing de l’Aube | 3 | 6 | 4 | 13 | 23 |
| Capuche du Poing de l’Aube | 1 | 6 | 2 | 9 | 17 |
| Sandales du Poing de l’Aube | 1 | 5 | 3 | 9 | 14 |
| Collier du Poing de l’Aube | 3 | 6 | 0 | 9 | 0 |
| Chapelet du Poing de l’Aube | 2 | 7 | 0 | 9 | 19 |
| **Set complet** | 21 | 57 | 12 | 90 | 119 |

Réduction de référence : **8,36 %**. L’intelligence devient dominante pour renforcer Frappe céleste. Le moine perd de la concentration et de la réserve de vie par rapport à son orientation polyvalente.

### Moine soutien endurant

| Pièce | CONC | INT | CONST | Budget pièce | ARM séparée |
| --- | --- | --- | --- | --- | --- |
| Bâton du Souffle Protecteur | 21 | 2 | 0 | 23 | 0 |
| Tunique du Souffle Protecteur | 10 | 2 | 6 | 18 | 70 |
| Pantalon du Souffle Protecteur | 6 | 1 | 6 | 13 | 34 |
| Capuche du Souffle Protecteur | 5 | 1 | 3 | 9 | 25 |
| Sandales du Souffle Protecteur | 3 | 1 | 5 | 9 | 21 |
| Collier du Souffle Protecteur | 8 | 1 | 0 | 9 | 0 |
| Chapelet du Souffle Protecteur | 7 | 2 | 0 | 9 | 29 |
| **Set complet** | 60 | 10 | 20 | 90 | 179 |

Réduction de référence : **11,89 %**. Privilégie la concentration et la protection. Sa faible intelligence réduit le plafond de Frappe céleste. Les soins exacts dépendent des coefficients de chaque sort ; aucun effet de soin supplémentaire n’est inventé.

## Raretés et étalonnage

Une rareté supérieure augmente le budget de caractéristiques selon les cinq coefficients demandés. Elle conserve l’orientation de build ; elle ne transforme pas automatiquement un briseur en tank. Les points gagnés ne sont pas répartis par simple multiplication et arrondi indépendant des sept pièces : on recalcule depuis le budget total.

| Rareté | Budget niveau 30 | Briseur FOR / DEX / CONST | Tank FOR / DEX / CONST |
| --- | --- | --- | --- |
| Commun | 60 | 47 / 6 / 7 | 18 / 14 / 28 |
| Peu commun | 75 | 59 / 8 / 8 | 23 / 18 / 34 |
| Rare | 90 | 71 / 9 / 10 | 27 / 22 / 41 |
| Épique | 105 | 83 / 10 / 12 | 32 / 25 / 48 |
| Légendaire | 127 | 100 / 13 / 14 | 38 / 31 / 58 |

### Repères d’armure

Chaque orientation possède une sous-fourchette à l’intérieur de celle de sa classe. Pour les chiffres de cette proposition, la position dans cette sous-fourchette vaut `0,65 × (niveau − 5) / 195 + 0,35 × rangRareté / 4`, avec un rang de rareté allant de 0 pour commun à 4 pour légendaire. On interpole la réduction entre les deux bornes, on la convertit en ARM par la formule inverse, puis on arrondit à l’entier le plus proche restant dans la sous-fourchette.

Ce calcul est un **repère d’étalonnage du document**, pas une nouvelle règle de combat. Il donne une progression contenue et place les builds offensifs dans le bas de la protection de leur classe, les endurants dans le haut. Les cibles restent définies pour le set seul.

L’armure d’une variante est distribuée entre corps 39 %, jambes 19 %, tête 14 %, pieds 12 % et main secondaire 16 %, avec redistribution des restes. Arme et cou n’en portent pas dans ce lot. Un grimoire ou un carquois portant de l’armure représente sa contribution à la tenue ; cela n’ajoute ni parade ni blocage.

### Contrôle des arrondis

1. Fixer le budget entier du set selon niveau et rareté.
2. Fixer ses trois totaux de caractéristiques à partir de l’orientation et de l’accent de famille ; redistribuer les restes par plus grande partie décimale, dans l’ordre des colonnes en cas d’égalité.
3. Réserver au moins un point de constitution aux jambes et aux pieds. Si le budget de constitution est inférieur à deux, prendre les points manquants sur la première caractéristique de la grille.
4. Fixer les enveloppes des sept pièces ; répartir la constitution puis les deux autres caractéristiques avec des valeurs entières, en conservant simultanément les totaux de pièces et de caractéristiques. L’arme reste sans constitution.
5. Calculer l’armure séparément, répartir ses entiers et vérifier sa réduction réelle avec la formule.
6. Comparer le set et ses mélanges utiles aux autres builds du même niveau et de la même rareté. Aucune ligne ne doit être ajoutée après ce contrôle sans être financée dans son enveloppe.

Un point peut changer de caractéristique entre deux raretés à cause des arrondis ; le budget global progresse. À bas niveau, les valeurs entières priment sur l’élégance d’un ratio. Les pièces doivent rester compréhensibles en jeu.

## Obtention et déploiement du catalogue

Conserver une voie accessible vers un set polyvalent commun complet : marchands, artisans et quêtes du palier. Les variantes atypiques peuvent venir de quêtes secondaires ou de recettes spécialisées. Elles représentent un **choix de style**, pas nécessairement une rareté plus élevée. Un guerrier offensif commun doit pouvoir exister sans attendre un légendaire.

| Rareté | Obtention proposée |
| --- | --- |
| Commun | Marchands, artisanat accessible, quêtes du palier |
| Peu commun | Recettes améliorées et quêtes secondaires |
| Rare | Expéditions, chaînes de quêtes et fabrication exigeante |
| Épique | Boss et longues chaînes de fabrication |
| Légendaire | Projet de quête et de fabrication dédié, avec une progression lisible |

Le catalogue comprend 44 familles polyvalentes et huit spécialisations supplémentaires illustrées au niveau 30 : **52 familles**, soit 260 variantes et 1 820 pièces si chacune est déclinée dans les cinq raretés. Ce volume n’est pas un objectif d’import immédiat. Introduire les orientations aux paliers qui offrent assez d’activités et de pièces pour rendre le choix intéressant ; ne pas multiplier automatiquement toutes les variantes à tous les niveaux.

## Conditions avant intégration

- **Deux budgets distincts** : conserver le budget de caractéristiques de 40 à 85 % pour les caractéristiques de classe et la constitution, et calibrer l’armure séparément selon les réductions visées. Cette séparation est validée ; les tableaux ne nécessitent aucun recalcul à ce titre.
- **Réduction cohérente entre combats** : les fourchettes sont calculées sur la formule en pourcentage ; elles ne doivent pas être présentées comme déjà valables pour toutes les ripostes PvE.
- **Niveau et classe réellement contrôlés à l’équipement** : les filtres de catalogue ne suffisent pas. Les restrictions de classe sont actuellement descriptives.
- **Constitution réellement appliquée à la vie maximale** : vérifier équipement et retrait, pas seulement la fiche de statistiques.
- **Pièces existantes** : créer de nouvelles références ou prévoir une réconciliation des bonus portés ; ne pas changer silencieusement les modèles des objets déjà équipés.
- **Pas de bonus caché de panoplie** : aucun bonus à deux, quatre ou sept pièces, aucun critique, vol de vie, blocage ou multiplicateur de dégâts ajouté dans ce document.
- **Formule offensive conservée** : le −20 reste en place lorsque la borne secondaire atteint ou dépasse la borne principale.

## Repères du projet

`JoueurController.php` porte la base `niveau × 5 + 6`. `SpellService.php` porte la conversion d’armure et les calculs distincts des ripostes de monstres et de boss. `CaracteristiqueService.php` additionne les sources d’armure du joueur. `DOCUMENTATION.md` décrit les emplacements, les caractéristiques et les limites des restrictions de classe. Les noms, les nouvelles répartitions et les modes d’obtention de cette proposition ne désignent pas des objets déjà intégrés.
