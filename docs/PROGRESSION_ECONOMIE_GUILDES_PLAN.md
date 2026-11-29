# Succès, banque, guildes, butins rares et marché

> Cahier de conception pour Alcazan Forest — 25 novembre 2026.
> **Statut : lots 0 à 6 développés le 25 novembre 2026** (règles livrées : `DOCUMENTATION.md` §40,
> chiffres : `SIMULATION_PROGRESSION.md`). Reste ce qui demande des joueurs : réglages sur observations,
> bêta, et les suites que le lot 6 renvoie à plus tard (bastion visitable, expéditions de guilde).
> Les cinq systèmes sont demandés par l'auteur. Leurs règles détaillées ci-dessous sont des
> choix de conception proposés ; les valeurs chiffrées sont des paramètres de départ à éprouver.
> Lire `DOCUMENTATION.md` avant l'implémentation ; ce plan complète notamment les §16, 18,
> 20, 21, 29, 34, 35 et 36. Il ne remplace pas les règles déjà livrées.

Accès direct : [succès](#3-le-livre-des-exploits) ·
[banque](#4-la-banque-de-maître-grippe-sou) ·
[guildes](#5-les-petites-actions-et-grands-chantiers-de-guilde) ·
[butins](#6-les-butins-exceptionnels) ·
[HDV](#7-les-prix-observés-à-lhôtel-des-ventes) ·
[architecture](#8-architecture-proposée) ·
[lots](#10-lots-de-développement-et-critères-de-livraison).

## 1. L'expérience recherchée

Le joueur doit toujours avoir une petite aventure possible, un objectif personnel visible et
un projet collectif auquel contribuer. Ses sessions font progresser quelque chose de durable.
La surprise vient du monde et du butin ; la satisfaction ne dépend pas uniquement de la chance.

**Boucle principale : choisir un objectif → jouer → obtenir une progression certaine et une
chance de découverte → décider quoi garder, vendre ou donner → montrer ce qui a été accompli.**

Exemple de session : Léa suit le succès « 100 monstres vaincus ». Sa guilde construit une forge
qui demande des peaux. Elle part chasser, avance son succès, rapporte des peaux et découvre une
relique. L'HDV lui permet d'observer les ventes de cette relique avant de choisir entre la vendre
et l'utiliser. Elle dépose une partie de son or à la banque et voit le chantier changer d'apparence.
À sa prochaine visite, les intérêts et la progression collective lui donnent des nouvelles à lire.

| Horizon | Promesse | Exemple |
|---|---|---|
| Quelques minutes | Terminer quelque chose | Une livraison à la guilde, un petit palier de succès |
| Une session | Choisir une aventure | Chasser une famille de monstres, terminer une quête |
| Quelques sessions | Préparer un résultat | Rassembler les composants d'une recette ou finir un chapitre |
| Plusieurs semaines | Construire une identité | Un titre, une collection, un bâtiment de guilde |
| Long terme | Laisser une trace | Trophées, exploits et histoire de la guilde |

Ces durées sont des objectifs d'expérience, pas des estimations de progression acquises.
Elles devront être mesurées avec les coûts PA/PM et la courbe du §34, pas avec les anciennes
valeurs des premiers chapitres de la documentation.

### 1.1 Principes de produit

- Une absence ne détruit pas la progression. Pas de série de connexions remise à zéro.
- Aucun clic obligatoire pour toucher les intérêts ; aucune contribution quotidienne imposée.
- Les succès récompensent des actions du jeu, pas le temps passé à ouvrir des menus.
- Les grandes récompenses sont surtout identitaires : titres, tenues, trophées, décorations.
- Le butin extraordinaire peut avoir une valeur marchande ; il ne devient pas une condition
  obligatoire pour gagner en PvP ou accéder à la suite de l'histoire.
- La banque reçoit de l'or du jeu, jamais des lucioles. Pas de conversion or/lucioles ajoutée ici.
- Le Pacte ne modifie ni le taux bancaire, ni les seuils de succès, ni la chance par tirage.
  Son apport de PA peut déjà augmenter le nombre de combats : le mesurer, sans prétendre que
  les probabilités identiques rendent les volumes obtenus identiques.
- Pas de récompense aléatoire payante ni de vente d'une remise à zéro de la malchance dans ce chantier.

### 1.2 Ordre recommandé

Commencer par **les succès et un premier chantier de guilde**, qui réutilisent le plus de systèmes
et donnent immédiatement une direction aux joueurs. Enregistrer les transactions HDV tôt pour
constituer l'historique. Ouvrir ensuite les butins exceptionnels et la banque après simulation.

Le bastion commence par un écran illustré et ses étapes visuelles. Une carte visitable, des
bâtiments posés librement ou une guerre de territoires seraient des projets distincts.

## 2. Socle existant et responsabilités à respecter

| Besoin | Existant à réutiliser | Travail nouveau |
|---|---|---|
| Niveau atteint | `niveau_joueur`, `LevelingService` | Lecture de condition de succès |
| Monstres et boss vaincus | `joueur_compteur`, `joueur_cumul`, `user_boss` | Seuils, attribution et récompenses |
| PvP | `PvpService`, `HonneurService`, anti-farm | Compteur de victoires éligibles aux succès |
| Quêtes terminées | `user_quete.is_done`, `QuestProgressionService` | Comptage distinct, chapitres de quêtes |
| Or reçu | `TypeCumul::OR_GAGNE` | Une mesure différente pour l'or d'aventure |
| Or et inventaire | `SacService` | Aucun autre écrivain de `user.money` ni des piles |
| Récompenses | `RecompenseService`, `RecompenseLigne` | Origine explicite et droits de remise durable |
| Titres et tenues | `cosmetique`, `cosmetique_joueur`, `GardeRobeService` | Sources succès, guilde, reliques |
| Guildes et grades | `GuildeService`, `GradeGuilde`, `joueur_guilde` | Chantiers et contributions |
| Ventes | `HotelVenteService`, `hotel_vente` | Historique statistique durable et agrégats |
| Audit | `JournalService`, `TypeEvenement` | Nouveaux faits typés et classification monétaire |

**Distinction essentielle : `JournalService` peut rater une écriture sans faire échouer une action,
et ses lignes sont purgées.** Il ne doit pas être le seul support d'un succès à vie, d'un intérêt
dû ou d'une récompense promise. Les états métier durables sont transactionnels ; le journal les
raconte. L'exception existante de l'anti-farm PvP reste bornée à sa fenêtre.

Ne pas recalculer tous les succès dans `/joueur/data/minimal` ni à chaque déplacement.
Déclencher seulement les familles concernées par l'action ; une réconciliation permet de
rattraper les états existants. Les nouvelles métadonnées ne cassent jamais le contrat commun
des attaques, notamment `droppedItems`, `level`, `killMessage`, `pa` et `needRefresh`.

## 3. Le livre des exploits

### 3.1 Structure des succès

Un **succès** appartient à une famille, comporte un ou plusieurs paliers et peut entrer dans
un chapitre. Chaque palier possède un code stable, un seuil, des points de prestige et une
récompense explicite. Les points ne se dépensent pas : ils montrent l'accomplissement.

Trois formes initiales suffisent : seuil d'une mesure, ensemble de conditions réunies, ensemble
de succès obtenus. Pas de langage de script ni de SQL saisi dans le maker. Les conditions sont
des types autorisés avec paramètres validés par le serveur.

| Famille | Paliers proposés | Nom ou récompense de sommet |
|---|---|---|
| Niveau | 5, 10, 20, 30, 50, 75, 100, 125, 150, 200 | « Ancien de la forêt » |
| Monstres vaincus | 10, 50, 100, 500, 1 000, 5 000, 10 000, 50 000 | « Fléau des fourrés » |
| Boss vaincus | 1, 5, 20, 50, 100, 500 | Trophée de boss et titre |
| Victoires PvP éligibles | 1, 10, 25, 100, 250, 1 000 | « Lame reconnue » |
| Quêtes distinctes terminées | 1, 5, 10, 25, 50, 100 | « La forêt se souvient » |
| Or gagné en aventure | 100, 1 000, 10 000, 100 000, 1 000 000 | « Fortune des chemins » |
| Récolte | 25, 100, 500, 2 500 unités, puis paliers par métier | Apparence d'artisan |
| Fabrication | 1, 10, 50, 250, 1 000 retraits de fabrication valides | « Main de maître » |
| Contribution de guilde | 1, 10, 50, 200 bons achevés | Titre personnel de bâtisseur |
| Collection | Ensemble de reliques ou de trophées défini | Cadre et titre de collection |

Les paliers supérieurs au contenu accessible restent en brouillon dans le maker. Ne pas publier
« 100 quêtes » si le monde n'en propose que quelques-unes. Les familles et seuils exposés au
client viennent du catalogue serveur.

**Un monstre vaincu = une mort effective, pas un coup porté ni l'épuisement entier d'un groupe.**
Les renforts de donjon comptent comme aujourd'hui ; les boss ont leur famille. La fabrication
compte au retrait, pas au lancement ni lors d'une annulation. Les unités récoltées sont celles
réellement obtenues par une action de récolte.

### 3.2 Récompenser sans créer une seconde course à la puissance

Proposition de points par palier : 5, 10, 20, 35, 50 selon la difficulté éditoriale, indépendamment
du type de mesure. La somme des points des paliers obtenus est la vérité ; un total mis en cache
doit rester reconstructible.

| Niveau de récompense | Contenu |
|---|---|
| Petit palier | Points de prestige ; parfois une petite récompense fixe d'or ou de consommables |
| Palier intermédiaire | Titre, élément visuel, recette de décoration |
| Grand palier | Tenue, trophée, illustration ou personnalisation de profil |
| Chapitre | Récompense unique thématique ; pas une répétition de toutes les récompenses de ses composants |

Pour la V1, pas de caractéristiques permanentes, pas de PA quotidiens et pas de lucioles dans
les succès. Cela évite de faire du PvP ou du collectionnisme une obligation pour optimiser
son personnage. Les petites récompenses d'or sont fixes, jamais proportionnelles au portefeuille.
Les cadres et décorations sont de nouveaux supports visuels à développer ; seuls titres et
tenues réutilisent directement la garde-robe actuelle.

Exemple de chapitre **« Les premiers pas de Limuren »** : atteindre le niveau 5, terminer les
quêtes désignées du parcours, récolter 20 ressources et retirer une fabrication. Il offre le
titre « Enfant des chemins ». Les références sont des ids ou codes de contenu validés ; les noms
de PNJ et les ids ne sont pas inventés en dur dans le moteur.

### 3.3 Ce que signifie exactement « argent obtenu »

Le cumul actuel `OR_GAGNE` inclut notamment les échanges et les ventes HDV. Il conserve cette
sémantique pour les statistiques existantes. **Il ne pilote pas un succès rémunéré** : deux
joueurs pourraient se rendre continuellement les mêmes pièces.

Ajouter `OR_AVENTURE_GAGNE`, alimenté au lieu qui connaît la cause :

| Origine | Compte pour le succès ? | Raison |
|---|---|---|
| Or de quête, coffre, butin PvE | Oui | Récompense produite par l'aventure |
| Échange entre joueurs | Non | Le même argent circule |
| Vente HDV | Non | Chiffre d'affaires, pas or nouveau gagné en aventure |
| Vente PNJ | Non en V1 | Évite les boucles achat/revente et la revente de cadeaux |
| Retrait bancaire | Non | Déplacement de son argent |
| Intérêts | Non | Revenu passif, suivi à part |
| Récompense de succès ou de guilde | Non | Évite qu'une récompense finance sa propre chaîne de succès |
| Crédit admin, remboursement | Non | Correction ou restitution |

Étendre la distribution par une origine métier typée, propagée aux appelants, ou comptabiliser
chez l'appelant après le résultat réellement remis. Choisir une seule approche. Ne pas ajouter
le compteur à `SacService`, qui ignore la cause. Chaque crédit ne peut compter qu'une fois.

### 3.4 PvP et exploitation des compteurs

Conserver `JOUEURS_TUES` comme statistique brute. Créer `VICTOIRES_PVP_ELIGIBLES` pour les succès :
victime différente de soi, pas de feu ami, gain théorique d'honneur strictement positif,
pas de farm de cette victime dans la fenêtre existante, comptes de test/admin exclus.
Utiliser le gain théorique avant plafonnement du solde d'honneur : un joueur déjà au plafond
doit pouvoir progresser. Réutiliser la décision anti-farm calculée **avant** la mort ; ne pas
relire le journal après l'écriture du kill courant.

Le seuil de niveau de la victime et une éventuelle ancienneté minimale restent des paramètres
à éprouver en bêta. Une adresse IP commune ne suffit pas à invalider une victoire. Les retours
de kills entre les mêmes comptes constituent un signal d'observation, pas une preuve automatique.
Les récompenses PvP restent cosmétiques et aucun chapitre général ne les impose.

### 3.5 Déblocage, remise et reprise des anciens personnages

États du palier : `en_cours → obtenu_a_reclamer → reclame`. La condition ne se perd plus une
fois enregistrée. Si une action franchit plusieurs paliers, tous sont obtenus ; l'écran peut
regrouper la notification. La récompense ne périme pas.

L'obtention fige la version et le contenu de la récompense. Modifier le catalogue ne change pas
une récompense déjà acquise. Une réclamation répétée renvoie le résultat antérieur, sans crédit
supplémentaire. Si une remise d'item est impossible, le droit demeure et rien n'est débité ni
marqué remis. « Tout réclamer » traite des droits indépendants et affiche les éventuels refus.

| Mesure historique | Reprise |
|---|---|
| Niveau | Niveau actuel, immédiatement |
| Monstres, boss, récolte, fabrication | Compteurs existants selon leur couverture réelle |
| Quêtes | Nombre distinct de quêtes marquées terminées |
| Or d'aventure | Départ à zéro à l'activation, date visible |
| PvP éligible | Départ à zéro ; aucun reclassement spéculatif des anciens kills |
| Contributions et collections nouvelles | Depuis leur introduction |

Ne pas reconstruire une carrière à partir des 90 jours de journal. Si une ancienne mesure est
une borne inférieure, le documenter dans l'administration. Une commande de réconciliation a un
mode simulation, ne retire jamais un succès obtenu et ne remet pas une récompense deux fois.

### 3.6 Écran et contenu éditorial

Livre accessible depuis le menu et le profil : résumé, catégories, recherche, « proches du but »,
« à réclamer », détail des récompenses et provenance du compteur. Trois succès au maximum peuvent
être suivis dans un petit panneau de jeu. Le suivi est une préférence, jamais une nouvelle source
de progression. Le profil public expose seulement les titres et exploits choisis par le joueur.

Les succès secrets donnent un indice et deviennent explicites après découverte. Ils ne masquent
pas les règles d'un coût ou d'une récompense. Notifications regroupées, animations désactivables,
pas d'annonce mondiale à chaque palier.

Le maker permet brouillon, publication, archivage, aperçu, validation des références, des seuils
croissants et des dépendances sans cycle. Un succès publié ne se supprime pas s'il a des droits
joueurs ; on l'archive. Un changement de condition incompatible crée une nouvelle version/campagne.
Une correction de texte ou d'équilibrage ne crée pas une nouvelle campagne et ne redonne aucun
droit. La version éditoriale du snapshot et l'identité de campagne sont deux notions distinctes.
Créer une campagne supplémentaire donnant à nouveau des récompenses est une décision explicite,
prévisualisée par le maker avec son coût et la population concernée.

## 4. La banque de Maître Grippe-Sou

### 4.1 Personnage et mise en scène

**Nom de travail : Maître Octave Grippe-Sou**, directeur autoproclamé de la Banque des Racines.
Minuscule comptoir, coffre immense, boulier en os, monocle trop grand. Il caresse les pièces,
déteste les retraits et annonce chaque petit rendement comme une révolution économique.

| Situation | Réplique proposée |
|---|---|
| Accueil | « Votre argent dort ? Scandaleux. Chez moi, il travaille. Principalement pour ma réputation. » |
| Taux modeste | « Une croissance discrète. Les grandes fortunes détestent faire du bruit. » |
| Taux favorable | « J'avais prévu cette embellie. Je prévois toutes les embellies, après vérification. » |
| Dépôt | « Enfin quelqu'un qui comprend la beauté d'une porte de coffre fermée ! » |
| Retrait | « Retirer ? Maintenant ? Mais vos pièces commençaient tout juste à s'attacher à moi. » |
| Gros solde | « Vous et moi avons beaucoup en commun. Surtout votre argent, si vous signez ici. » |
| Explication des règles | « Lisez le contrat. Mon enthousiasme n'a aucune valeur contractuelle. » |

L'humour est dans les dialogues et les animations. Le contrat visible affiche le vrai taux,
le plafond, l'assiette, l'heure de clôture et les intérêts estimés. Aucun vol arbitraire, frais
caché, rendement négatif ou faillite surprise dans la V1.

### 4.2 Produit bancaire proposé

Un compte d'or par joueur, ouvert gratuitement au niveau 10 après une courte quête introductive
et une adresse vérifiée. Ces conditions limitent l'ouverture de comptes jetables sans bloquer
le jeu ordinaire. Retraits toujours possibles pour un compte existant, même si son adresse
change ensuite ou si les nouveaux dépôts sont suspendus.

- Dépôt et retrait d'entiers strictement positifs ; aucun découvert.
- Transfert bourse/banque immédiat, sans frais en V1.
- Les dépôts prennent uniquement l'or disponible après réservations d'échange.
- L'or bancaire ne paie ni HDV ni quête automatiquement : le joueur retire explicitement.
- Retraits libres ; pas de durée de blocage ni de taxe de sortie.
- Un seul taux par jour pour tout le serveur, tiré une fois et persisté.
- Crédit automatique à la clôture ; présence et clic du joueur sans effet.
- Les intérêts restent en banque et peuvent eux-mêmes devenir rémunérables le lendemain.

V1 : opérations dans l'écran Banque accessible depuis le menu ; le PNJ et sa quête présentent
le service, sans obliger à refaire un trajet à chaque retrait. Aucun prétendu « or protégé de
la mort » : ne pas inventer une perte d'or actuelle pour vendre l'intérêt du dépôt.

### 4.3 Taux quotidiens et plafond

**Barème de simulation**, à valider avec la distribution réelle des fortunes :

| Humeur du banquier | Taux par jour | Probabilité |
|---|---:|---:|
| « Prudence souveraine » | 0,01 % | 30 % |
| « Expansion mesurée » | 0,02 % | 40 % |
| « Vent dans les coffres » | 0,03 % | 25 % |
| « Générosité accidentelle » | 0,05 % | 5 % |

Moyenne théorique : **0,021 % par jour**, soit 21 or pour une assiette de 100 000 or.
Maximum rémunérable proposé : **100 000 or par compte** ; le surplus est conservé mais ne
rapporte pas d'intérêts. Le maximum créé est donc 50 or par compte et par journée.
À assiette stable, l'espérance sur 30 jours est 630 or, sans supposer un réinvestissement.
Pour 1 000 comptes au plafond, cela représente environ 21 000 or créés par jour : c'est une
simulation de charge monétaire, pas une prévision de population.

Ne pas utiliser des taux de plusieurs pourcents par jour sans simulation : 2 % capitalisés
quotidiennement multiplieraient un capital non plafonné par environ 1 377 en un an.

Le taux du jour est connu dès son début. Les taux futurs ne sont pas exposés. Les probabilités,
plafonds et barèmes sont versionnés, avec prise d'effet au prochain jour non ouvert ; un jour
déjà commencé ne change jamais de règle. Aucune variation personnalisée selon les achats ou
le comportement du joueur.

### 4.4 Assiette anti aller-retour

Une journée bancaire est l'intervalle **[00 h UTC, 00 h UTC le lendemain)**, toujours 24 heures.
L'interface traduit les heures dans le fuseau du joueur et affiche la prochaine clôture exacte.
Ce calendrier est distinct du reset des donjons ; ne pas réutiliser leur clé de jour.

**Assiette = minimum du solde bancaire observé pendant la journée, limité au plafond.**
Le dépôt du jour ne remonte pas ce minimum ; un retrait peut le diminuer. Un nouveau compte
commence avec un minimum de zéro. Les opérations à la frontière règlent d'abord le jour terminé,
puis commencent le nouveau jour sous le même verrou.

| Situation, taux du jour 0,02 % | Assiette | Intérêt |
|---|---:|---:|
| 10 000 or conservés toute la journée | 10 000 | 2 or |
| Dépôt de 10 000 à 23 h 59 sur compte vide | 0 | 0 or |
| 10 000 au départ, retrait de 4 000, redépôt plus tard | 6 000 | 1,2 or accumulé |
| 200 000 conservés | 100 000 | 20 or |

Les fractions ne sont pas des pièces dépensables. Avec un taux en points de base entiers
(1 point de base = 0,01 %), conserver un reste en dix-millièmes de pièce :

```text
assiette = min(minimumJournalier, plafondDuJour)
numerateur = assiette * tauxPointsDeBase + restePrecedent
interetCredite = quotientEntier(numerateur, 10000)
nouveauReste = numerateur modulo 10000
```

Le reste demeure au compte, même après retrait intégral ; aucun arrondi au supérieur à chaque
opération. Un capital minuscule finit par rapporter une pièce, pas une pièce garantie par jour.
Préciser à l'écran que retirer fait baisser l'estimation du jour, et que redéposer ne la restaure pas.

### 4.5 Règlement et garanties comptables

`BanqueService` ouvre les transactions des opérations. `BanqueReglementService` est le seul
calculateur de clôture et s'exécute dans la transaction fournie. Aucun service ne modifie
directement l'or de poche : les transferts passent par `SacService`.

Verrouiller le joueur puis son compte ; conserver cet ordre partout. Capturer l'heure serveur
après acquisition du verrou. Avant tout dépôt/retrait, régler les jours échus chronologiquement,
ouvrir le jour courant puis appliquer l'opération. Un solde courant ne suffit pas pour recalculer
une journée passée : conserver minimum, taux, plafond, reste avant/après et montant versé.

Le scheduler appelle `app:banque:regler` par petits lots. Une transaction par compte, pas une
transaction pour toute la population. Il matérialise aussi les taux des jours manquants dans
l'ordre avec une clé unique par jour : concurrence et reprise ne provoquent jamais de nouveau
tirage pour un jour déjà créé. En cas de panne, les jours manquants utilisent le barème versionné
applicable à leur date ; aucun historique n'est tiré au barème courant par facilité.

Un rattrapage paresseux partage exactement le même moteur. Une absence ne fait perdre aucun jour.
Pour une très longue interruption, traiter par lots bornés et reprendre avant d'autoriser une
mutation ; ne pas tronquer la dette d'intérêts. Signaler un rattrapage en cours, sans faire croire
au joueur que son retrait a été effectué. La lecture peut présenter un solde réglé jusqu'à une
date explicite ; elle ne doit jamais publier une estimation comme solde disponible.

**Invariants :** dépôt/retrait conserve `bourse + banque` ; règlement augmente la somme du seul
intérêt ; un règlement par `(compte, jour)` ; solde et reste jamais négatifs ; pas de crédit sans
écriture durable du mouvement dans la même transaction. Ce grand livre bancaire est obligatoire,
à la différence du journal général tolérant aux erreurs.

Les clés d'idempotence des transferts sont liées au joueur, à l'opération et au hash du payload.
Même clé et autre montant = conflit. Une répétition retourne les mêmes mouvements. Un retrait
doit également vérifier les bornes numériques de la bourse ; ne pas rendre le dépôt inaccessible
en autorisant un montant que le modèle existant ne sait plus restituer.

### 4.6 Effets sur l'économie et le profil

`BANQUE_DEPOT` et `BANQUE_RETRAIT` sont des transferts, `BANQUE_INTERET` une création monétaire.
Les mouvements ne gonflent pas `OR_GAGNE`/`OR_DEPENSE` lors de simples transferts ; les intérêts
ont un cumul distinct `INTERETS_BANCAIRES_GAGNES`. Aucun ne nourrit `OR_AVENTURE_GAGNE`.

Proposition pour le classement richesse : **bourse + principal bancaire crédité**, pas seulement
la bourse ; ne pas inclure les fractions, intérêts futurs ou prix demandés des annonces HDV.
L'API de classement reste portée par `ClassementService`. Afficher clairement cette définition,
réviser la requête et son indexation ; ne pas ajouter un second solde total persistant.

Le plafond par compte ne neutralise pas le multi-compte. Mesurer la concentration des intérêts,
les transferts circulaires et les ouvertures récentes ; ne pas prétendre déduire une identité
réelle d'une adresse email. Si l'émission est trop forte, réduire les paramètres pour les jours
futurs ou suspendre les nouveaux dépôts. Les retraits et intérêts déjà dus restent honorés.

## 5. Les petites actions et grands chantiers de guilde

### 5.1 Un tableau vivant

Le cœur du système est un **bastion de guilde illustré**, amélioré par des projets communs.
Chaque membre peut contribuer un peu ; une guilde de trois personnes doit pouvoir finir son
premier chantier. Les recrues candidates n'y contribuent pas tant qu'elles ne sont pas acceptées.

Trois activités complémentaires :

| Activité | Exemple | Effet |
|---|---|---|
| Livraison directe | Donner 5 bois ou 2 peaux | Remplit un besoin du chantier |
| Bon de service personnel | Récolter 5 unités ou vaincre 3 monstres d'une famille | Donne une unité d'effort au chantier |
| Choix collectif | Choisir la forge ou le jardin comme prochain projet | Donne une direction au groupe |

Les nombres sont configurables par projet et doivent être rapportés aux PA/PM réellement
disponibles. Un bon de service s'appuie sur une activité existante, pas sur un bouton à cliquer
vingt fois. Le joueur choisit parmi plusieurs tâches adaptées à son niveau et ses métiers.

### 5.2 Premier chantier jouable

**La Halte des racines** : illustration en trois états, puis une quatrième à l'achèvement.

| Étape | Besoins de prototype | Apparence | Résultat |
|---|---|---|---|
| Déblayer | 15 bons de service | Ruine dégagée | Première page de chronique |
| Charpente | 100 bois et 40 minerais désignés | Structure dressée | Emblème de chantier |
| Aménager | 30 pièces fabriquées et 1 000 or | Halle éclairée | Titre personnel des contributeurs, décor de guilde |

Les ressources du tableau sont des rôles éditoriaux : le maker doit choisir les objets et
recettes existants. La V1 ne débloque pas une mécanique de recette restreinte à la guilde.
Une extension peut ajouter une expédition collective ; elle devra alors se brancher sur les
verrous et règles de `DonjonInstanceService`, sans en créer une variante parallèle.

Après la halte, proposer des branches : **forge** (identité artisanale), **jardin** (récolte),
**salle des cartes** (exploration), **galerie** (trophées). Au lancement, leur récompense reste
visuelle ou ouvre du contenu ; pas de +10 % de dégâts cumulatifs qui rendraient les grandes
guildes indispensables. Pas de durabilité des bâtiments ni de frais d'entretien obligatoires.

### 5.3 Régulation des contributions

- Un chantier majeur actif à la fois, avec étapes ordonnées et besoins figés au lancement.
- Coût fixe par projet en V1 : aucun prix qui monte ou baisse quand quelqu'un rejoint/quitte.
- Un joueur peut achever au plus trois bons de service par semaine ; les disponibilités
  reviennent au reset hebdomadaire, sans accumulation au-delà de trois ni série de connexion.
- La semaine commence le lundi à 00 h UTC ; son intervalle et le prochain reset sont fournis
  par le serveur. Un changement d'heure locale ne crée ni semaine courte ni quota supplémentaire.
- Un seul bon accepté à la fois. Sa progression utilise un instantané des compteurs à l'acceptation.
- Un bon accepté ne périme pas au changement de semaine ; sa complétion consomme un emplacement
  de la semaine de complétion. Le serveur vérifie le quota à la remise, pas seulement au choix.
- Le quota est personnel et global aux guildes : quitter/rejoindre ne le remet pas à zéro.
- Les livraisons directes ne sont pas soumises au quota des bons, mais sont plafonnées au besoin
  restant. Les bons portent les unités d'effort, les livraisons les ressources : pas de conversion
  ouverte qui permettrait de remplacer tout le travail par l'or d'un joueur riche.
- Une livraison de 100 quand il manque 3 est refusée avec la quantité restante ; aucune
  consommation partielle silencieuse. Le joueur confirme un nouveau montant.

Les dons sont consommés définitivement, jamais stockés dans un coffre que le chef pourrait vider.
Le bon explique à l'avance s'il constate une action ou consomme des objets. Aucun double débit
à sa remise. Une fabrication est comptée au retrait, une récolte dans le monde, un combat au kill.

### 5.4 Droits, départs et fin du chantier

Baron et officiers peuvent lancer un projet selon `GradeGuilde` étendu. V1 : choix annoncé dans
la chronique, pas de moteur de vote. L'annulation d'un projet n'est possible qu'avant la première
contribution ; ensuite il reste ouvert sans échéance. Un vote consultatif peut venir plus tard.

Un départ ne rend pas les dons. Le bon actif est abandonné, son instantané ne se transfère pas
à une autre guilde. Les contributions validées restent dans la chronique. Les cosmétiques
personnels acquis restent au joueur ; l'accès aux services du bastion dépend de l'appartenance
courante. Exclure quelqu'un juste avant la fin ne lui retire pas sa récompense : tout contributeur
ayant rempli au moins un bon ou une livraison minimale définie obtient un droit à l'achèvement,
même s'il a quitté la guilde. Ce droit n'est distribué qu'une fois par version de projet et joueur,
pour éviter la collecte répétée du même cadeau dans plusieurs guildes.

En cas de dissolution, le projet est archivé, ses apports ne sont pas remboursés et aucune
récompense de fin n'est créée s'il n'a pas été terminé. Les droits déjà acquis sont conservés.
La confirmation de dissolution décrit cette conséquence. Une exclusion de guilde ne peut pas
supprimer l'historique d'une contribution ni faire baisser la progression du chantier.

### 5.5 Présentation et ton social

Afficher « Ce qu'il nous manque », « Ce que je peux faire » et la prochaine transformation.
Les contributions récentes sont racontées : « Nara a livré les dernières pièces de charpente ».
Les membres peuvent masquer les notifications collectives. Pas de classement des moins actifs
ni de rappel culpabilisant. Une synthèse hebdomadaire dans le jeu suffit.

Le prestige personnel de bâtisseur vient des bons achevés et des projets auxquels on a contribué,
pas de la seule valeur marchande des dons. Le chiffre d'or donné peut exister dans l'historique
privé de guilde, sans devenir la mesure publique de la valeur d'un membre.

## 6. Les butins exceptionnels

### 6.1 Donner une histoire au gros drop

Trois objets de prototype suffisent : une relique de faune, une relique de créature magique et
un trophée de boss. Chaque objet a un nom, une silhouette reconnaissable et une courte histoire.

Exemples éditoriaux : **Larme de l'Aube** sur une famille de créatures lumineuses, **Cœur de
l'écorce ancienne** sur les gardiens forestiers, **Couronne du roi sans saison** sur un boss.
Ce sont des propositions de contenu, pas des monstres ou objets supposés déjà installés.

Pour la V1, une relique est un `Objet` échangeable via les circuits existants. Une interaction
explicite peut la consommer pour déverrouiller un cosmétique personnel via `GardeRobeService`.
La consommation et l'attribution sont atomiques ; posséder déjà le cosmétique interdit une
nouvelle consommation. Il n'est pas nécessaire d'inventer tout de suite des objets liés au
personnage ou des équipements à affixes aléatoires.

Une arme à effet inédit, un familier de gameplay ou une monture demanderaient chacun un vrai
système : ne pas les présenter comme de simples lignes de butin. Une apparence d'arme nécessite
également son support de rendu avant d'être promise au joueur.

### 6.2 Probabilités lisibles

| Catégorie de test | Chance par mort éligible | Usage |
|---|---:|---|
| Composant remarquable | 0,5 % = 1/200 | Fabrication et marché |
| Relique exceptionnelle | 0,05 % = 1/2 000 | Cosmétique remarquable et échangeable avant usage |
| Trophée de boss | 1 % = 1/100 | Rencontres moins fréquentes, à calibrer par verrou |

Le dernier taux n'est pas comparable à celui d'un monstre courant sans connaître le nombre
d'occasions de tuer le boss. **Le budget d'apparition se calcule sur les kills éligibles réels.**

Avec `p = 0,0005`, la probabilité d'au moins un drop après `n` kills indépendants vaut
`1 − (1 − p)^n`. Cela donne environ 39,4 % après 1 000 kills, 63,2 % après 2 000 et 95 % après
5 990. « Un sur 2 000 » ne veut jamais dire « garanti au 2 000e ».
À 20 kills éligibles par jour, l'attente moyenne théorique serait 100 jours ; ce volume est une
hypothèse, pas une mesure du jeu. Le maker doit montrer ces projections avant publication.

### 6.3 Une progression certaine en parallèle

V1 : pas de garantie cachée sur la relique marchande. Une collection de **souvenirs de chasse**
avance en parallèle : un souvenir tous les dix kills éligibles de la famille, 100 souvenirs pour
un cosmétique alternatif annoncé. Ce cosmétique n'est ni la même relique ni un objet revendable.
Le compteur de souvenirs est personnel, sans pile échangeable ; la dépense est une opération
atomique distincte du cumul à vie. Une progression visible explique la distance au prochain souvenir.

Ainsi, la chasse conserve une surprise rare sans laisser les joueurs malchanceux sans résultat.
Un éventuel système de garantie du drop lui-même sera un lot séparé avec ses propres compteurs,
son reset et son impact sur l'offre HDV ; ne pas ajouter les deux mécanismes implicitement.

### 6.4 Attribution et protection contre les doublons

V1 : le butin exceptionnel suit le bénéficiaire actuel du butin de la mort, sans ajouter une
loterie par membre présent. Avant activation sur un boss, documenter son chemin réel de remise
(mort ou coffre) : un seul tirage, jamais un tirage à la mort puis un autre à l'ouverture.
Une évolution vers une attribution de groupe devra définir les contributions et les droits des
absents avant de multiplier les occasions.

Le tirage est serveur, injecté dans les tests, fondé sur des entiers ; le client n'envoie ni
chance ni résultat. Le succès du combat, le tirage, le droit au butin et son résultat figé sont
dans la même transaction. Une requête répétée pour la même mort ne retire pas les dés.

Un identifiant unique de fait de mort distingue les morts successives d'un même groupe de
monstres qui repop. Ne pas utiliser seulement `monstre_id` ou `monstre_carreau_id` comme clé.
Pour un boss, lier le droit à l'occurrence de kill/expédition déjà validée ; l'ouverture du
coffre consomme ce droit une fois. Un rollback ne publie ni annonce ni gain.

Il faut également dédoublonner la **requête de combat** : une même requête rejouée ne doit pas
tuer le monstre suivant d'un groupe et fabriquer ainsi une nouvelle occurrence valide. Ajouter
un identifiant d'action lié au joueur et une réponse persistée/rejouable dans les chemins concernés,
avec politique de rétention et rejet des anciennes clés documentés. La seule unicité du droit
de butin ne protège pas de cette répétition. Les clients web et mobile envoient la même clé lors
d'une reprise réseau, une nouvelle clé pour une nouvelle action volontaire.

Si la remise ne peut pas se faire immédiatement, persister un droit de récompense avec le tirage
déjà décidé. Le joueur peut le réclamer plus tard ; ouvrir/refermer le sac ne change jamais le
résultat. Cette mécanique doit respecter les éventuelles règles de capacité réellement appliquées.

### 6.5 Administration et effets visuels

Étendre le maker de sources de butin avec chance exacte, quantité, famille de collection,
prévisualisation des revenus et simulateur. Ne pas confondre une chance indépendante très faible
avec les poids relatifs des lignes de coffres du §29 : une urne choisissant forcément une ligne
rare parmi trois lignes rares en donnerait une à chaque ouverture.

Réutiliser le pipeline de butin existant et `RecompenseService` pour les récompenses structurées ;
ne pas ajouter un tirage dans chacun des contrôleurs. Les anciennes lignes `monstre_objet` restent
compatibles, notamment les conditions de métier du dépeceur.

Une découverte peut afficher un effet sobre, un son désactivable et une carte d'objet. L'annonce
de guilde est facultative ; l'annonce serveur est désactivée en V1. Le prix HDV éventuel est
présenté comme historique observé, jamais comme « Vous venez de gagner 100 000 or ».

## 7. Les prix observés à l'hôtel des ventes

### 7.1 Ce qui est mesuré

**Une vente conclue et payée est une observation. Une annonce n'est qu'un prix demandé.**
Les retraits, expirations, échanges directs et ventes PNJ n'entrent pas dans cette statistique.
Le regroupement porte sur `(typeItem, itemId)`, jamais sur le nom. Des variantes de qualité
imposeront de nouvelles clés si le jeu les introduit ; elles n'existent pas dans le modèle actuel.

Sur chaque fiche d'objet et dans le formulaire de dépôt, présenter :

- Prix moyen par unité sur 7 jours, et sur 30 jours.
- Médiane des prix unitaires par transaction, volume d'unités et nombre de ventes.
- Nombre d'acheteurs/vendeurs distincts sous forme de seuil de fiabilité, sans leurs identités.
- Courbe quotidienne, dates exactes, fraîcheur du calcul et état « données insuffisantes ».
- Plus bas prix actuellement demandé, dans un bloc distinct et nommé comme tel.
- Comparaison du prix saisi avec l'observation, sans remplir ni modifier le prix à la place du joueur.

Le lot reste indivisible et son prix total reste le montant de paiement. La quantité est visible
partout où apparaît un prix unitaire.

### 7.2 Formules et exemple

```text
moyenneUnitaire = somme(prixTotalDesVentes) / somme(quantiteVendue)
prixUnitaireTransaction = prixTotal / quantite
```

Exemple : 10 bois vendus 100 or et 1 bois vendu 30 or donnent **130 / 11 = 11,82 or/unité**,
pas 20. La médiane non pondérée des deux prix unitaires, 10 et 30, vaut 20 : elle décrit une
transaction typique, tandis que la moyenne décrit une unité vendue. Nommer cette différence
dans l'infobulle. Ne jamais utiliser `HotelVente::getPrixUnitaire()` pour ces calculs : il
arrondit au supérieur pour l'affichage actuel. Conserver prix total et quantité exacts.

La moyenne 30 jours se calcule avec les sommes, jamais par moyenne des 30 moyennes quotidiennes.
Une médiane 30 jours ne se calcule pas à partir des médianes quotidiennes : relire les observations
de la fenêtre ou employer une structure statistique explicitement choisie plus tard.

Comparer les 7 derniers jours avec les 7 précédents seulement si les deux fenêtres ont assez
de données. Le taux de variation vaut `(moyenneRecente / moyennePrecedente − 1) × 100` ; si la
référence manque ou vaut zéro, afficher « — ». Aucun prix zéro pour « pas de vente ».

### 7.3 Marché mince et transactions suspectes

Seuil d'affichage d'une référence proposée : au moins **10 ventes, 5 acheteurs et 5 vendeurs
distincts** dans la fenêtre. Sous le seuil : « Pas assez de ventes pour estimer un prix », avec
le volume disponible ; aucun prix conseillé. Cela concerne particulièrement les reliques rares.

Ces seuils ne prouvent pas qu'un prix est honnête. Surveiller les ventes répétées entre mêmes
paires, allers-retours d'un objet, prix très éloignés des observations antérieures et volumes
concentrés. Ne pas exclure automatiquement une vente parce qu'elle est chère : une découverte
rare peut réellement faire monter le prix.

V1 : les moyennes portent sur toutes les ventes valides, hors comptes techniques/admin identifiés.
Les anomalies déclenchent un drapeau interne ; une décision admin motivée peut écarter une
observation de la référence publique sans l'effacer. Recalculer alors les fenêtres affectées.
L'écran admin garde la série brute, les exclusions et leurs raisons ; le public voit le nombre
de ventes retenues et la mention d'éventuelles exclusions. Ne pas présenter ce mécanisme comme
une protection complète contre les faux échanges entre complices.

### 7.4 Source durable et agrégation

Créer `hdv_transaction` au moment du passage effectif à `VENDUE`, dans la même transaction que
le transfert, avec `annonce_id` unique, type/id, quantité, montant, frais de dépôt historiques,
acheteur, vendeur et date de vente serveur. Le snapshot du nom sert à l'audit, pas au regroupement.
Une écriture métier obligatoire ne passe pas par le journal tolérant aux erreurs.

Les lignes `hotel_vente` vendues conservées peuvent être reprises exactement : prix, quantité,
acheteur et `closedAt` existent. Reprise rejouable par `annonce_id`, rapport des lignes incomplètes
et date de couverture affichée. Ne pas inventer les ventes absentes à partir d'annonces actives.

`HdvStatistiqueService` est le seul calculateur. Une commande incrémentale recalcule des agrégats
quotidiens `(type, item, jour)` toutes les 15 minutes ; une commande complète permet de les
réparer. Garder les observations détaillées au moins 180 jours, les agrégats plus longtemps.
Les médianes et participants distincts des fenêtres restent calculés depuis les observations
retenues. La purge ne détruit pas les ventes encore nécessaires au recalcul des fenêtres.

Stocker les dates en UTC. Les fenêtres sont roulantes sur des bornes explicites, au moment de
la dernière génération ; les jours de courbe sont UTC et indiqués comme tels. Les données
affichées peuvent avoir 15 minutes de retard, avec leur date ; la vente ne dépend pas du cache.

## 8. Architecture proposée

### 8.1 Nouveaux services et frontières transactionnelles

| Service proposé | Responsabilité exclusive |
|---|---|
| `SuccesService` | Évaluer les conditions et enregistrer les paliers obtenus ; sans flush interne dans l'action appelante |
| `SuccesReclamationService` | Ouvrir la transaction de réclamation, verrouiller les droits et remettre les récompenses |
| `BanqueService` | Ouvrir compte, déposer, retirer, exposer l'état bancaire |
| `BanqueReglementService` | Matérialiser et régler les journées selon les versions applicables |
| `GuildeProjetService` | Lancer, contribuer et terminer les projets ; transactions propres pour les actions utilisateur |
| `GuildeServicePersonnelService` | Accepter/remettre les bons et tenir les quotas personnels |
| `ButinExceptionnelService` | Tirage et droit durable dans la transaction du combat/coffre |
| `HdvStatistiqueService` | Requêtes, agrégats et qualité des observations HDV |

Les noms sont indicatifs ; les responsabilités sont le contrat. Aucun constructeur existant
ne reçoit une dépendance insérée au milieu sans mise à jour des tests à arguments positionnels.
Les règles métier nouvelles doivent être testables avec une horloge et un générateur aléatoire
injectables. Les services de valeur continuent de ne pas ouvrir leur propre transaction.

Pour les succès fondés sur des compteurs déjà persistés, une réconciliation peut réparer un
déblocage manquant. Pour un événement non reconstructible (tirage, intérêt, remise), enregistrer
le droit dans la transaction qui produit le fait. Une tâche asynchrone n'est acceptable que si
sa demande est écrite durablement dans cette même transaction, avec reprise et dédoublonnage.
La V1 privilégie les appels ciblés synchrones et évite d'introduire un bus d'événements général.

Une erreur de notification n'annule pas un gain enregistré. Les notifications Mercure sont
envoyées après commit, sur les topics autorisés ; les écrans relisent l'état après reconnexion.
Une panne de journalisation reste tolérée ; une panne du registre de droits ne l'est pas.

### 8.2 Modèle de données minimal

| Table proposée | Nature | Contraintes et champs déterminants |
|---|---|---|
| `succes_definition` | Contenu | Code unique, famille, condition typée, paramètres validés, version, publication |
| `succes_palier` | Contenu | Définition, code stable, seuil, points, récompense, version |
| `joueur_succes` | Runtime | UNIQUE joueur/palier/version de campagne, obtenu/reclamé, récompense figée |
| `banque_compte` | Runtime | UNIQUE joueur, solde, reste, dernier jour réglé, minimum du jour courant |
| `banque_bareme` | Configuration versionnée | Prise d'effet unique, taux pondérés, plafond ; historique immuable après usage |
| `banque_jour` | Runtime serveur | UNIQUE jour, taux retenu, plafond et version figés |
| `banque_reglement` | Runtime | UNIQUE compte/jour, assiette, intérêts et restes avant/après |
| `banque_mouvement` | Runtime | Compte, type, montant, soldes avant/après, idempotence et référence de règlement |
| `guilde_projet_definition` | Contenu | Code/version, étapes, besoins, visuels, récompenses |
| `guilde_projet` | Runtime | Guilde, définition/version, besoins figés, statut, progression |
| `guilde_contribution` | Runtime | Projet/étape, joueur, type, quantité réellement consommée, clé de requête unique |
| `guilde_bon_definition` | Contenu | Type de compteur, cible, seuil, unité d'effort |
| `joueur_guilde_bon` | Runtime | Joueur, projet/guilde, instantané, état, semaine de remise |
| `joueur_guilde_quota` | Runtime | UNIQUE joueur/semaine, nombre de remises ; indépendant de la guilde |
| `guilde_recompense_joueur` | Runtime | Droit figé, UNIQUE joueur/code de récompense/version, attribution/remise |
| `butin_exceptionnel_definition` | Contenu | Source, chance rationnelle, récompense, collection, version |
| `butin_exceptionnel_droit` | Runtime | UNIQUE occurrence/source de tirage/bénéficiaire, résultat figé, état de remise |
| `joueur_collection_chasse` | Runtime | UNIQUE joueur/famille, progression de souvenirs et dépenses |
| `hdv_transaction` | Runtime | UNIQUE annonce, vente exacte, statut d'inclusion statistique |
| `hdv_stat_jour` | Runtime dérivé | UNIQUE type/item/jour, sommes et volumes recalculables |

Les détails en sous-tables (besoins, étapes, dépendances) sont à normaliser lors du schéma ; un
JSON est acceptable pour un snapshot immuable, pas comme substitut aux contraintes d'unicité.
La préférence des trois succès suivis peut tenir dans un stockage de préférences existant,
sinon une petite table dédiée. Les titres restent dans `cosmetique`, jamais dupliqués.

Le quota est verrouillé avec le joueur ; le projet est verrouillé pour chaque consommation.
Définir un ordre global compatible avec les machines existantes avant d'intégrer les dons et
la dissolution : ne jamais appeler une transaction de guilde depuis une transaction joueur
qui prend les mêmes verrous dans l'ordre inverse. Les essais de concurrence font partie du lot.

### 8.3 API et erreurs

Les routes suivantes sont des propositions cohérentes avec les POST existants, pas des endpoints livrés.

| Domaine | Routes proposées | Données principales |
|---|---|---|
| Succès | `/api/succes/livre`, `/suivre`, `/reclamer` | Catégories, progression, droits, récompenses, codes stables |
| Banque | `/api/banque/etat`, `/ouvrir`, `/deposer`, `/retirer`, `/historique` | Bourse disponible, banque, assiette, reste expliqué, taux et clôture |
| Guilde | `/api/guilde/projets`, `/projet/lancer`, `/projet/contribuer`, `/bon/accepter`, `/bon/remettre` | Besoins, contributions, quotas, droits |
| Butin | `/api/butin/droits`, `/reclamer`, `/collections` | Résultats déjà tirés, collection et remise |
| Marché | `/api/hotel/statistiques` | Type/id, fenêtres, moyenne, médiane, volumes, qualité, génération |

Les suffixes abrégés d'une ligne reprennent le préfixe de domaine de cette ligne. Les lectures
d'historique sont paginées par curseur. Les mutations acceptent `requestId` quand elles peuvent
être rejouées ; l'identité du joueur vient de l'authentification, jamais du payload.

Réponse monétaire : valeurs autoritaires de bourse et banque après commit, montants effectifs,
date serveur, référence d'opération. Les montants et compteurs sont bornés côté serveur ; prévoir
des chaînes décimales dans l'API si un BIGINT peut dépasser les entiers sûrs JavaScript.

Erreur structurée proposée : `{code, message, etat?}` ; 400 pour refus métier, 403 pour permission,
409 pour état périmé/idempotence conflictuelle, 422 pour payload invalide. Les DTO prennent une
chaîne validée pour les enums et la résolvent par `tryFrom()`, afin d'éviter le 500 connu.

### 8.4 Front web et mobile

Utiliser `GameModal` et `ModalShell`, tokens et CSS Modules existants. Les modales restent en
`width: 100%` avec `max-width`, jamais en `vw`. Les informations détaillées peuvent avoir une
page dédiée ; aucun composant lourd ajouté sur chaque tuile de carte.

Le web peut livrer le premier parcours, mais l'API et la recette de validation doivent inclure
le mobile existant : lecture et réclamation des succès, dépôt/retrait, contributions, statistiques
HDV. Aucun écran ne dépend exclusivement d'un survol. Respecter les retours au premier plan,
réponses périmées, reconnexions et petits écrans. Ne pas qualifier le système de terminé pour
les joueurs mobiles tant que ces actions essentielles ne leur sont pas accessibles.

## 9. Équilibrage, mesure et exploitation

### 9.1 Tableau de bord économique

Étendre `TypeEvenement::fluxMonetaire()` et le tableau de bord avec les créations/destructions
réelles : intérêts et récompenses d'or créent, frais HDV et dons consommés détruisent, ventes
entre joueurs et dépôts/retraits transfèrent. Le prix demandé d'une annonce ne devient jamais
une destruction ; les frais de dépôt restent dans leur champ dédié.

Suivre chaque semaine : émission d'intérêts, or en circulation bourse/banque, part immobilisée,
créations par les nouvelles récompenses, destruction par chantiers, volumes/prix HDV et
concentration des fortunes. Les agrégats du journal peuvent être incomplets ; réconcilier les
intérêts depuis le grand livre obligatoire et les ventes depuis `hdv_transaction`.

Avant ouverture de la banque, simuler petits, moyens et très gros soldes pendant 30, 90 et 365
jours, avec comptes inactifs, apports réguliers, retraits et dispersion entre plusieurs comptes.
Proposition de seuil d'alerte : intérêts supérieurs à 5 % de l'or créé par le gameplay actif
sur 7 jours. Ce seuil sert à enquêter, pas à modifier automatiquement les taux historiques.
Si la base de comparaison est nulle ou trop petite, regarder les montants absolus.

Avant un drop rare, estimer `kills éligibles × probabilité`, puis la quantité effectivement
consommée pour les cosmétiques. Une relique qui ne disparaît jamais peut s'accumuler même avec
une chance faible. Les activités de guilde consomment des ressources courantes, pour leur donner
un débouché sans exiger les reliques chanceuses.

### 9.2 Mesurer l'intérêt des joueurs

| Question | Indicateur |
|---|---|
| Le joueur comprend-il son prochain but ? | Premier succès suivi, temps avant la première récompense |
| Les succès orientent-ils vers le monde ? | Variété des activités après consultation du livre |
| Les petites guildes participent-elles ? | Contributeurs uniques rapportés aux membres, par taille de guilde |
| Les projets avancent-ils à un rythme agréable ? | Temps par étape et abandons, dons concentrés ou répartis |
| La chasse reste-t-elle satisfaisante sans drop ? | Progression des souvenirs et retour qualitatif des joueurs |
| La banque soutient-elle l'aventure ? | Dépôts/retraits, dépenses de jeu après retrait, capital immobilisé |
| Le marché devient-il plus lisible ? | Couverture des objets avec assez de ventes, délai de vente |
| Le jeu donne-t-il envie de revenir ? | Retour J1/J7/J30 par cohorte, accompagné d'entretiens |

Un retour J7 signifie ici au moins une session le septième jour UTC après l'inscription ;
mesurer séparément le retour dans une fenêtre de sept jours si utile, sans mélanger les deux.
Exclure comptes techniques et anciens comptes des cohortes de nouveaux inscrits. Avec une petite
population, présenter les effectifs et les témoignages ; ne pas attribuer une hausse à un système
sur quelques joueurs ni supposer qu'une session plus longue est toujours une réussite.

### 9.3 Publication et exploitation

Chaque système a un interrupteur serveur. Le désactiver interdit de nouveaux engagements,
mais permet de retirer son or et de récupérer les droits déjà acquis. Une panne du scheduler
bancaire ou des agrégats doit produire une alerte de retard observable.

Les nouvelles tables de runtime, y compris `banque_jour`, barèmes historiques en usage,
contributions et statistiques HDV, sont ajoutées explicitement à `EXCLUDE` de
`scripts/content-dump.sh` avant le premier dump. Les définitions de contenu sont versionnées
dans le seed. Les barèmes bancaires sont des paramètres d'exploitation versionnés : importés
par une commande dédiée, jamais écrasés par `content-load.sh`.

Les ids stables et versions de contenu sont indispensables : importer un seed ne doit pas
casser des droits joueurs. Refuser la suppression d'une définition référencée ou conserver
des snapshots autonomes complets. Ne pas modifier `SANITIZED` pour ces fonctionnalités.

Lors du développement réel : sauvegarde de la base avant migration, diff Doctrine relu,
migration sur dev et test avec `DATABASE_URL` explicite pour `chusei_test`, vérification des
schémas et tests. Les nouvelles FK doivent être présentes en test aussi, malgré la dette connue.
Toute modification réelle du contenu se termine par `./scripts/content-dump.sh`.

La suppression d'un compte ferme sa banque et arrête les intérêts futurs, archive les contributions
avec identité anonymisée et traite les droits personnels selon la politique du compte. Conserver
les écritures comptables nécessaires sous l'identité anonymisée, pas un pseudo figé public. Adapter
`SuppressionCompteService` avant ouverture ; ne pas supprimer une guilde ou un historique collectif
par cascade depuis un compte individuel.

## 10. Lots de développement et critères de livraison

### Lot 0 — Contrats, mesures et migrations

Vérifier les points de crédit et les sources de compteurs, documenter leur couverture. Arrêter
les types d'origine de récompense, clés d'idempotence, ordre des verrous et format d'erreur.
Ajouter la capture durable des ventes HDV pour commencer à accumuler des observations.
Faire un rapport de simulation des taux et des occasions de drop avec des volumes explicités.

**Fini quand :** une vente simultanée ne produit qu'une observation, un rollback n'en laisse
aucune ; les tables runtime sont exclues du seed ; le rapport distingue hypothèses et mesures.

### Lot 1 — Succès jouables

Livre, suivi de trois objectifs, paliers, origine d'or d'aventure, PvP éligible, réclamation
atomique, titres de garde-robe et réconciliation. Catalogue initial : les cinq familles demandées
(niveau, monstres, joueurs, quêtes, argent), plus un chapitre introductif. Commencer par 25 à 40
paliers accessibles, pas par des centaines de fiches vides.

**Fini quand :** un nouveau joueur comprend et réclame son premier succès ; un vétéran retrouve
ses paliers prouvables ; cinq réclamations concurrentes ne donnent qu'une récompense ; un échange
circulaire d'or et un kill anti-farm ne font pas avancer les nouveaux compteurs.

### Lot 2 — Premier chantier de guilde

Une halte en trois étapes, bons de service, quotas, contributions exactes, droit de récompense
durable, chronique et illustrations d'étape. Aucun château visitable ni guerre de territoires.

**Fini quand :** trois joueurs peuvent contribuer par des activités différentes, le dernier
apport ferme l'étape une seule fois, quitter/rejoindre ne recrée pas le quota, et un contributeur
exclu avant la fin conserve son droit à la récompense finale.

### Lot 3 — Références de prix HDV

Reprise exacte des ventes conservées, agrégats, fenêtres 7/30 jours, moyenne pondérée, médiane,
volumes, fiabilité, courbe et intégration au formulaire de vente. Administration des exclusions.

**Fini quand :** l'exemple 130/11 donne 11,82 ; une annonce invendue n'affecte pas le prix ; un
objet sans données n'affiche pas zéro ; une exclusion se répercute dans les fenêtres et reste auditée.

### Lot 4 — Chasse aux reliques

Trois reliques avec leurs sources, tirage unique, remise durable, souvenirs, collection et
consommation vers la garde-robe. Maker et présentation du butin. Déployer d'abord sur un périmètre
de monstres dont le chemin de mort est vérifié, puis sur les boss et instances.

**Fini quand :** une réponse réseau perdue ne redonne pas de tirage ; le dernier monstre d'un
groupe et son repop sont deux occurrences distinctes ; un coffre de boss ne double pas le butin ;
le cosmétique alternatif s'obtient sans chance ni achat ; les attaques gardent leur contrat.

### Lot 5 — Banque et banquier

PNJ, quête, compte, taux globaux, minimum journalier, fractions, grand livre, scheduler avec
reprise, classement richesse et tableau de bord. Paramètres ouverts seulement après simulation.

**Fini quand :** dépôt/retrait conservent l'or total ; deux workers ne versent pas deux intérêts ;
un dépôt juste avant minuit ne rapporte rien pour le jour écoulé ; trente jours hors ligne donnent
le même résultat qu'un règlement quotidien ; aucun retrait n'efface des intérêts acquis.

### Lot 6 — Mobile, réglages et enrichissement

Parité des actions essentielles, retours au premier plan, accessibilité, ralentissements réseau,
catalogue enrichi et réglages à partir des observations. Les phases web peuvent être testées
avant ce lot, mais la mise à disposition générale doit annoncer précisément la couverture mobile.

**Fini quand :** les parcours complets passent sur web et mobile, les tableaux économiques sont
lisibles et les problèmes observés en bêta sont corrigés. La carte visitable de bastion, les
expéditions de guilde et les nouveaux supports cosmétiques peuvent ensuite devenir des lots dédiés.

## 11. Recette transverse à transmettre au développeur

| Domaine | Scénarios obligatoires |
|---|---|
| Succès | Multi-palier, condition inconnue, récompense modifiée après obtention, double réclamation, ancien joueur, cycles de chapitres |
| Or | Don entre joueurs, remboursement, intérêt, récompense de succès : aucun ne nourrit l'or d'aventure ; crédit de quête compté une fois |
| PvP | Feu ami, victime trop faible, même victime dans la fenêtre, joueur au plafond d'honneur, anti-farm mesuré avant la mort |
| Banque | Minuit exact, mois/année, changement d'heure locale, petits soldes et fractions, retrait/redépôt, concurrence avec échange/HDV |
| Rattrapage | Scheduler interrompu, deux workers, plusieurs mois hors ligne, changement futur de barème, aucun tirage de taux rejoué |
| Guildes | Double dernier don, quantité excessive, ressources réservées, exclusion avant récompense, dissolution, changement de guilde, reset hebdomadaire |
| Butin | Tirage aux bornes, chance zéro/100 %, rollback, répétition réseau, repop, métier requis, boss/coffre, remise différée |
| HDV | Lots de tailles différentes, arrondis, ventes simultanées, exclusion corrigée, peu de participants, fenêtre vide, objet renommé/supprimé |
| Clients | Refus avec message visible, réponse périmée ignorée, aucune clé d'attaque perdue, relecture après reconnexion, clavier et tactile |
| Exploitation | Sauvegarde/restauration, seed sans runtime, migrations test/dev, suppression/anonymisation, interrupteurs et droits encore réclamables |

Pour les tirages, tester le générateur injecté et les bornes plutôt qu'attendre un drop rare
dans un test probabiliste instable. Les tests de concurrence utilisent de vraies transactions
sur une base isolée. Les tests de classement comparent la concordance des données, pas une
position absolue dans une base de test persistante.

## 12. Décisions proposées pour lancer le chantier

1. Succès principalement cosmétiques, avec seuils lisibles et points de prestige non dépensables.
2. « Argent obtenu » signifie or d'aventure pour les récompenses ; l'ancien cumul brut reste intact.
3. Banque à taux commun aléatoire, capital intact, minimum journalier, rendement plafonné,
   retraits libres et règlements hors ligne automatiques.
4. Micro-actions de guilde sous forme de livraisons et de petits objectifs réels ; trois bons
   hebdomadaires proposés, un chantier persistant et aucun entretien obligatoire.
5. Reliques rares échangeables avant consommation, avec progression de collection certaine
   vers une récompense alternative ; aucun objet obligatoire uniquement accessible par chance.
6. Prix HDV tirés des ventes réelles, moyenne par unité, médiane et volumes, absence de référence
   quand le marché est trop mince.
7. Développement par lots avec observations dès le début. Les taux, plafonds, coûts, probabilités
   et seuils supérieurs restent réglables sans réécrire les services ni les clients.

Le premier livrable à commander est le **lot 0 puis le lot 1**, suivi d'un chantier de guilde
complet. Ils permettent de tester si les joueurs se donnent des objectifs et coopèrent avant
d'ouvrir toutes les nouvelles sources de monnaie et de butin.
