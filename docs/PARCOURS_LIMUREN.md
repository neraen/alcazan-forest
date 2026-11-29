# Premier voyage : la sève noire

Parcours installé dans `chusei` le 25 novembre 2026. Contenu éditable avec les makers existants.
Il réalise un premier arc complet, du personnage gueux à une première enquête résolue à Limuren.
Le parcours comprend désormais huit quêtes, avec deux relais ajoutés sur la route le 25 novembre 2026.
Ce lot ne déploie pas les quarante quêtes de la proposition `QUETES_NIVEAUX_1_50.md`.

## Intention et ordre

Le joueur apprend un geste parce qu'un personnage en a besoin, puis le réemploie sans nouvelle leçon.
Le commerce entre joueurs, les guildes, les alignements et les donjons sont présentés comme des suites possibles,
jamais comme des conditions exigeant une population déjà présente sur le serveur.

| Quête | Donneur et lieu | Ce qu'on pratique | Fin |
|---|---|---|---|
| La sève noire (1) | Leopold, Tutoriel Boisé (6,11) | Journal, déplacement, 3 petits combats, classe, **port réel de l'arme**, interaction, butin garanti, potions, lecture du Profil | 10 000 XP + 45 or, fiole conservée, 4 potions données avant le second combat |
| Ce que la forêt veut bien donner (2) | Ysée, bois de Hal (6,10) | Apprentissage chez Eolan, une récolte au choix, modes de récolte et karma | 1 500 XP + 25 or, récolte conservée |
| Rien ne se forge tout seul (10) | Maëlle, Armurerie & Auberge (9,8) | Une recette parmi les 7 métiers, lancement, attente, **retrait**, livraison du résultat | 2 000 XP + 30 or + 2 potions |
| Les graines prennent la route (11) | Bertille, bois de Hal (7,14) | Préparer un voyage, prendre le colis, conserver une adresse | Colis et itinéraire ; sa livraison est validée chez Dezelle |
| Le bois garde la trace (15) | Silas, bois de Hal nord (11,10) | Examiner un arbre, conserver un indice, trouver le témoin suivant | 500 XP, écorce conservée pour Orrin |
| Ce que charrie l’Auberlême (16) | Orrin, rivière de l’Auberlême (19,7) | Confier l’écorce, prélever sur le pont, relier deux observations | 750 XP + 1 potion |
| Des racines et Dezelle (5) | Dezelle, Limuren centre (6,7) | Remise de preuves, 3 libellules, déduction avec erreur récupérable, rencontre plus résistante, choix narratif | Total : 11 000 XP + 100 or + 2 potions + Capuche du Novice |
| De quoi tenir la route (12) | Marin, Armurerie & Auberge (6,8) | Comprendre la vente, payer une commande, préparer la suite | 1 000 XP + 2 potions contre 10 or, puis 40 or + 6 potions avant l’objectif niveau 4 |

Les deux quêtes de métiers sont **facultatives** : aucune n'est un prérequis de l'enquête.
Les sept recettes produisent un nécessaire de route, demandé par Maëlle : chaque spécialité contribue au même besoin.
Aucune obligation d'oublier un métier ; les objets et compteurs nécessaires sont vérifiés par le serveur.
La vente est suggérée mais non imposée : Marin accepte les économies du joueur. Il ne prétend pas vérifier une vente.
Le Profil et l'utilisation d'une potion sont expliqués à l'occasion d'un besoin, sans imposer une dépense de points
ni exiger de se blesser pour cocher une étape.

## Rencontres et placements

Les variantes utilisent des cases où les créatures sont **déjà peintes** dans les fonds : aucun ennemi invisible ajouté sur une case vierge.

| Rencontre | PV | Puissance | Placement / groupe existant |
|---|---:|---:|---|
| Jeune psilofrost | 75 | 4 | Tutoriel (9,10), groupe 1 ; (9,3), groupe 5 |
| Psilofrost suintant | 150 | 9 | Tutoriel (9,12), groupe 6 |
| Libellule des roseaux | 200 | 10 | Courmasse (7,15), groupe 10 |
| Libellule porte-sève | 360 | 14 | Courmasse (16,4), groupe 9 |

8 individus par groupe, repop 15 s. L'import initialise seulement un groupe dont la variante change ; le relancer ne restaure pas sa population ni sa vie.
Nodule, aile noircie et aile ordinaire : butins garantis. Les autres monstres de la Courmasse gardent leurs caractéristiques ; les dialogues conseillent explicitement de ne pas les engager.
La porte-sève est une rencontre de monstre plus résistante, **pas un boss d'instance** et sans mécanique de boss annoncée.

Prélèvement (10,11), orties (8,10), frêne (9,8), séchoir (8,12), matériaux déplacés à Limuren (10,8), carte 4.
Le fer existant en (11,8) est réutilisé. Le frêne remplace uniquement le placement du chêne niveau 40 au camp ; le modèle du chêne et les autres placements sont conservés.
Le séchoir est une interaction de récolte réservée au Dépeceur : c'est un exercice sur une peau préparée, clairement annoncé comme tel, et non une simulation de kill personnel.
Les variantes des psilofrosts réemploient le portrait existant, les PNJ les sprites existants.

## Filets contre les impasses

- Fiole récupérable au même point après 30 s ; colis au dépôt de Bertille (8,14) après 60 s.
- Matériaux d'exercice récupérables après 120 s ; aucun de ces objets n'a de valeur de revente.
- Pas de condition de niveau intermédiaire obligeant à farmer avant la suite.
- Les chasses et fabrications se comptent depuis l'entrée de leur étape ; annuler un craft ne valide rien.
- La fausse déduction revient à la question, sans coût et sans récompense.
- Le choix final donne la même puissance de récompense : préserver la pousse ajoute 2 karma ; l'étude ajoute 0.
- Les itinéraires figurent aussi dans les introductions de quêtes, lisibles dans les archives du journal.
- La fin de quête est vérifiée contre une seconde demande de récompense.

## Adaptations du moteur et du web

`ActionType::EQUIPER_EQUIPEMENT = 17` : vérifie une ligne `user_equipement` pour le joueur et l'objet demandés.
Aucune consommation, aucun flush et aucune nouvelle table. Éditable dans le QuestMaker ; objectif lisible dans le journal.
Les quatre armes sont des alternatives dans la même étape : une seule doit être portée.

`GameContent` conserve l'arc 2 et référence trois armes nouvelles (24, 25, 26). Les anciennes références 22/23/24
désignaient une capuche niveau 46, des bottes et un id absent. Les récompenses des actions 1–4 ne redonnent plus
un deuxième arc ni 1 000 or : l'effet de classe donne déjà l'arme correcte.

Le web affiche un repère discret vers Leopold. Le tour des commandes devient **facultatif**, quittable et en français.
Le contraste de sa bulle est corrigé ; il n'interrompt plus automatiquement la première arrivée.
Le contenu de quête et la condition d'équipement passent par le même backend pour le mobile ; l'app mobile n'a pas été exécutée pendant ce lot.

## Installation, sauvegarde, parties existantes

- Sauvegarde complète avant installation : `backups/avant-parcours-20261125.sql` (privée, non versionnée).
- Import reproductible : `scripts/install-parcours.php` ; manifeste : `seeds/lots/parcours-limuren-012.json`.
- Simulation : `docker exec -i symfony-backend php < scripts/install-parcours.php`.
- Application : `docker exec -i symfony-backend php -- --apply < scripts/install-parcours.php`.
- **Après toute modification : `./scripts/content-dump.sh`.** Pas de push automatique.
- La simulation ouvre une transaction puis l'annule ; MySQL peut néanmoins avancer ses compteurs AUTO_INCREMENT.
- Les séquences 1/2 de la quête 1 et 6/7 de la quête 5, les actions 1–4/8/9/10 et les progressions joueur sont conservées.
- Un joueur déjà au choix de classe reprend à ce choix ; un joueur déjà à l'ancienne conclusion peut terminer directement.
  Une quête déjà achevée reste achevée : ce lot n'efface ni progression, ni inventaire, ni personnage.
- La quête 2 vide est réutilisée ; la quête de démonstration 6 n'est pas modifiée.

## Validation

`scripts/verify-parcours.py` crée des personnages QA ordinaires et joue les huit quêtes par HTTP : vrais pas de déplacement,
passages, attaques, apprentissages, récoltes, fabrication, équipement, vente et livraison. Aucun gain joueur accordé en SQL,
aucune téléportation de test. Il vérifie notamment le refus avant équipement, les objectifs non accomplis, la fabrication
avant retrait, la mauvaise déduction récupérable et la seconde récompense refusée.

Les attaques de ce contrôle n'attendent pas le cooldown du client : **ce n'est pas un chronométrage humain**.
Les résultats par classe sont consignés dans `backups/parcours-resultat-*.json`, sans jetons dans le dépôt.
Les comptes créés restent identifiables par `backups/parcours-qa-*.json`, sont exclus des classements publics et ne sont pas inclus dans le seed.

Premier parcours archer complet : 208 pas, 30 attaques, 33 PA consommés, 2 potions utilisées ; niveau 4, 567 PA et 592 PM restants.
Tests PHP ciblés quêtes/équipement : 68 tests, 288 assertions réussies, avec avertissements de dépréciation préexistants.
`doctrine:schema:validate` : mappings et schéma valides. Accueil et journal vérifiés dans le navigateur.
Un essai humain reste utile pour ajuster la longueur des dialogues et le rythme de lecture.

Résultats historiques des quatre parcours à six quêtes, avant les deux relais (25/11/2026) :

| Classe | Pas | Attaques | Potions utilisées | Niveau final | PA restants | PM restants |
|---|---:|---:|---:|---:|---:|---:|
| Archer | 208 | 30 | 2 | 4 | 567 | 592 |
| Guerrier | 214 | 19 | 1 | 3 | 574 | 586 |
| Sorcier | 214 | 24 | 2 | 4 | 582 | 606 |
| Moine | 216 | 24 | 1 | 4 | 572 | 584 |

La régénération horaire peut intervenir pendant les essais : les soldes ne sont pas une mesure brute des coûts.
Le guerrier finit un niveau plus bas car le moteur actuel donne l'XP par attaque et ses combats demandent moins de coups ;
aucune étape de ce parcours n'exige le niveau 4. Les quatre récoltes et les sept recettes ont été exécutées par API.
Le passage sorcier a terminé ses six quêtes ; son déplacement de rangement après le parcours a rencontré un autre compte QA.
Le vérificateur recharge désormais les occupations entre personnages pour éviter cet artefact de test.

## Relais de la route — 25/11/2026

Bertille oriente maintenant vers **Silas**, au tournant du bois de Hal nord (11,10).
L'écorce se prélève sur l'arbre dénudé déjà peint en (8,9), à quelques pas du chemin.
Silas conserve sa place ; il demande de poursuivre vers **Orrin**, rive sud de l'Auberlême (19,7).
Orrin récupère l'écorce, puis demande de prélever de l'eau depuis les planches du pont (20,4).
Le joueur traverse ensuite vers la rive nord et poursuit vers Limuren. Aucun retour au camp n'est imposé.

Chaîne de disponibilité : Bertille → Silas → Orrin → Dezelle. Les quêtes de Dezelle déjà commencées
ou terminées restent telles quelles : aucun état joueur n'est réécrit. Les anciennes séquences et leurs ids
sont conservés. Les deux nouveaux prélèvements sont sans métier, coûtent 1 PA, ont une recharge personnelle
courte de 30 s et donnent des objets de preuve sans valeur de revente.

Sprites réutilisés, pas de nouvel asset généré : Silas utilise `maitreGuildeSkin`, Orrin `pnjTutorialSkin`.
Les points de prélèvement utilisent le repère interactif sans image afin de conserver l'arbre et le pont du décor.
Les descriptions de PNJ et les indications de Bertille ont été adaptées. Tout reste éditable dans les makers.

Sauvegarde avant extension : `backups/avant-relais-pnj-20261125.sql`. Le même import rejouable et le même manifeste
incluent les nouveaux éléments ; le vérificateur couvre maintenant les deux relais, les refus sans preuve,
le blocage de Dezelle avant Orrin, la seconde récompense refusée et le passage par le pont.

Validation de l’extension : un archer neuf a terminé les **8 quêtes**, avec **224 pas** (contre 208 avant les relais), 30 attaques et 2 potions utilisées. Il reste 565 PA et 576 PM. Les deux refus sans preuve, le déverrouillage de Dezelle après Orrin et le refus de récompenser Orrin une seconde fois sont vérifiés. La réapplication de l’import conserve les mêmes ids, sans doublon.

## Révision du parcours — 25/11/2026

Leopold explique la forêt, ses habitants et la situation du personnage retrouvé inconscient. Les dialogues
utilisent des repères du décor, sans coordonnées ; les coordonnées de ce guide restent des repères d’édition.
Ysée est désormais au bois de Hal (6,10), Eolan en (6,12), Maëlle dans le quartier Armurerie & Auberge
(9,8). Des orties, un frêne et un séchoir sont disponibles près de la halte ; le fer existant est conservé.
Les points du camp restent utilisables. La caisse de matériaux accompagne Maëlle (10,8).

Chaque objectif de terrain est précédé d’une demande : `PARTIR` (ActionType 18) avance la quête,
pose l’instantané des compteurs et répond `closeDialogue: true`. Web et mobile ferment alors la fenêtre.
Les validations comptées sont désactivées tant que le compteur est insuffisant. Le serveur garde ses
contrôles ; fermer une fenêtre seul ne valide rien. Les étapes et actions historiques conservent leurs ids.
Les indices restent dans le journal pendant la tâche.

Le choix de classe remet cinq pièces de panoplie en plus de l’arme : veste, pantalon, bottes, capuche et pendentif.
Chaque caractéristique ajoutée par pièce vaut +1 ou +2 ; dextérité/force pour l’archer, force/dextérité
pour le guerrier, intelligence/concentration pour le sorcier, concentration/intelligence pour le moine.
Les cinq pièces supplémentaires passent par les lignes garanties de la récompense du choix, donc par
RecompenseService et SacService, sans nouveau mécanisme d’inventaire. Les ids figurent dans le manifeste.
Les armes existantes gardent leurs valeurs : changer leur modèle ferait diverger les bonus déjà appliqués aux joueurs qui les portent. Aucun équipement porté n’est retiré aux joueurs.

Après l’enquête et l’achat de provisions, Marin donne 40 pièces et six potions AVANT de demander
le niveau 4. Le joueur choisit combats et détours facultatifs ; la validation repose sur le niveau réel.
Les personnages ayant déjà terminé cette quête ne sont pas remis en arrière.

La formule de dégâts et sa plage `maximum − 20` lorsque la secondaire dépasse la principale sont
conservées conformément au choix de conception : la concentration agit sur la régularité.

Validation de la révision : 76 tests PHP ciblés, 1 503 assertions ; analyse JSX et TypeScript mobile
réussies ; schéma Doctrine valide. Parcours réel API du sorcier QA 71 : huit quêtes terminées,
niveau 4, 297 pas, 26 attaques, deux potions consommées, 569 PA et 503 PM restants.
Les timings d’attaque du script ne représentent pas une session humaine avec cooldown client.
Export final effectué avec `scripts/content-dump.sh`, sans push.
