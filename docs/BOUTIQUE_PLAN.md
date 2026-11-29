# Boutique, monnaie parallèle et abonnement — plan (25/11/2026)

Statut : **lots 0 à 2 et comptes du lot 3 livrés le 25/11/2026** (`DOCUMENTATION.md` §34 à §37), le reste est une
proposition. Règles dans `Config\BoutiqueConfig`, prix et libellés dans `boutique_article`.

## 1. Ce que disent les chiffres

| Fait vérifié avant le lot 0 | Conséquence |
|---|---|
| Régénération 10 PA/h et 20 PM/h, caps 600/800 | 240 PA/jour, réserve pleine en 60 h (PM : 40 h) |
| Chaque coup donnait 180 à 240 XP, quels que soient le sort et le monstre | vendre des PA, c'était vendre des niveaux à prix fixe |
| Niveau 1 → 2 = 10 000 XP, niveau 100 = 26 780 XP | courbe presque plate : tout surplus se voyait vite |

Depuis le lot 0, l'XP dépend du coup et le niveau 100 demande 234 500 XP. Niveau atteint en
dépensant **tous** ses PA à 200 XP l'un (borne haute : sans quêtes ni mort, départ 600 PA) :

| Profil | PA/jour | Rapport | J7 | J30 | J90 | J365 |
|---|---:|---:|---:|---:|---:|---:|
| Gratuit | 240 | ×1,00 | 25 | 50 | 79 | 129 |
| **Abonnement + fioles (maximum proposé)** | **314** | **×1,31** | **28** | **56** | **88** | **140** |
| *Joueur ordinaire : 60 % de ses PA, 160 XP l'un* | 144 | — | 15 | 34 | 58 | 101 |

L'ancienne courbe donnait 98 contre 114 à J30 : l'écart entre payeur et gratuit passe de
16 à 6 niveaux.

Règle fondatrice : **le plus gros payeur ne dépasse jamais ×1,31 le rythme d'un joueur gratuit**,
quelle que soit la somme. Toute nouvelle offre qui touche PA/PM entre dans ce budget.

## 2. Prérequis (lot 0) — livrés

Contrôle des PA sur les monstres et les sorts sur soi, XP liée au combat, courbe, cap non
destructeur, bug de régénération, réapparition des monstres en production : voir
`DOCUMENTATION.md` §34.

Adresse vérifiée, mot de passe oublié et âge : livrés aussi (`DOCUMENTATION.md` §37).
`CompteService::motifDeRefusRecharge` est la porte que le paiement devra appeler. ⚠️ On joue sans
adresse confirmée, et chaque inscription donne 600 PA : le multi-compte reste plus rentable qu'une fiole.

Les caps et la régénération sont propres à chaque joueur depuis le lot 2 (`EnergieService::bareme`).
Le guide public et le tour guidé web citent en toutes lettres le barème de base.

## 3. La monnaie parallèle : les **Lucioles** (nom de travail)

Oui, il en faut une, pour une raison concrète : à environ 5 % + 0,50 $ par paiement, une vente
à 1 € perd près de la moitié en frais, une recharge à 10 € environ 10 %.

- **1 € = 100 lucioles, toujours.** Pas de bonus de volume : le prix en euros affiché à côté de
  chaque article reste exact, et personne n'est poussé au gros lot.
- Recharges 2 / 5 / 10 / 20 €. Tous les prix sont des multiples de 50 : pas de reliquat piégé.
- **Deux soldes** : `achetées` et `offertes`. Les offertes partent en premier, donc les achetées
  restent remboursables tant qu'elles ne sont pas dépensées.
- **Gagnables en jeu** : environ 15 par semaine via une quête hebdomadaire. Un joueur gratuit
  s'offre une tenue en quelques mois, ou une fiole de temps en temps.
- **Jamais échangeables ni convertibles en or.** Ni échange, ni HDV, ni PNJ. Le jeton revendable
  contre de l'or est écarté : il fait entrer l'or payé dans une économie qui n'a aujourd'hui
  presque pas de puits.
- Une seule monnaie premium. Pas de seconde devise, pas d'échange à étages.

## 4. Le catalogue

### 4.1 Énergie (plafonnée)

| Article | Effet | Prix | Limite par compte |
|---|---|---:|---|
| Fiole d'élan | +60 PA (6 h de régénération) | 100 (1 €) | 3 par 7 jours glissants |
| Fiole de marche | +120 PM (6 h) | 50 (0,50 €) | 3 par 7 jours glissants |

- Effet immédiat, **pas d'objet dans le sac** : sinon fioles stockées, échangées, revendues.
- Refusée si elle ferait dépasser le cap, en disant combien il faut dépenser d'abord.
- **Garde de tête** : fiole d'élan refusée aux N premiers du classement XP (`ClassementService`).
  Acheter sert à suivre, pas à mener. N dépend de la population (3 au départ).
- Le compteur de limite est global, quelle que soit l'origine des lucioles.

### 4.2 Abonnement « Pacte de la forêt » — 4,99 €/mois

| | Gratuit | Pacte |
|---|---:|---:|
| PA par heure | 10 | **12** |
| PM par heure | 20 | **24** |
| Réserve de PA | 600 (60 h) | **900 (75 h)** |
| Réserve de PM | 800 (40 h) | **1 200 (50 h)** |
| Tenue, titre ou cadre mensuel | — | 1, conservé à vie |
| Pseudo couleur de luciole | — | oui |

La **réserve** est l'argument à mettre en avant : elle ne donne rien à qui se connecte chaque
jour, elle évite seulement de perdre son week-end. La régénération reste à +20 %.
À l'expiration, rien n'est retiré (déjà garanti par `EnergieService::regenerer`). Payable en euros, ou **30 jours pour
500 lucioles** sans reconduction : ce second mode est plus simple, et accessible en jouant.

### 4.3 Cosmétiques — là où devrait venir l'essentiel des ventes

Le skin est déjà une image nommée `img/classes/<classe>_<sexe>.png` : une tenue est un suffixe
de fichier, sans effet de jeu.

| Article | Prix |
|---|---:|
| Tenue de classe | 300–600 |
| Titre sous le pseudo, cadre de profil | 100–150 |
| Changement de pseudo | 300 |
| Changement d'apparence (sexe du personnage) | 200 |
| Bannière et couleurs de guilde (offertes par un membre) | 400 |
| Emplacement de configuration de barre de sorts | 150 |

### 4.4 Les idées que je retiendrais en plus

1. **Banquet de la forêt** (300) : pendant 12 h, **tous** les joueurs gagnent +1 PA/h, le donateur
   est nommé dans le chat. Un seul banquet à la fois, les suivants font la queue. Payer enrichit
   tout le monde, donc l'écart ne bouge pas.
2. **Repos, gratuit pour tous** : la moitié des PA perdus au cap va dans une réserve de 300,
   récupérable à 60 par jour. Le gratuit absent une semaine revient avec quelque chose, ce qui
   rend l'offre payante acceptable.
3. **Offrir** un Pacte ou une tenue à un autre joueur.
4. **Pack fondateur** (9,99 €, période de lancement) : tenue exclusive, titre, 500 lucioles.
5. **Chronique saisonnière** (plus tard) : piste gratuite + piste payante **100 % cosmétique**.

### 4.5 Ce qu'on ne vend pas

Or, équipement, ressources, XP, bonus de butin, accélération de fabrication, annulation de mort,
entrées de donjon, coffres aléatoires, honneur ou karma. Une ligne dans `GuidePage` doit le dire.

## 5. Architecture

### 5.1 Tables

| Table | Rôle | Dump |
|---|---|---|
| `boutique_article` | catalogue (code, famille, prix, effet, limite, actif) | contenu : **versionné** |
| `luciole_compte` | `achetees`, `offertes` par joueur | `EXCLUDE` |
| `luciole_mouvement` | grand livre **append-only**, cause, référence, solde après | `EXCLUDE` |
| `boutique_commande` | recharge ou abonnement payé, statut, référence prestataire | `EXCLUDE` |
| `boutique_achat` | article obtenu (limites glissantes, possession cosmétique) | `EXCLUDE` |
| `abonnement` | lot 3 : référence prestataire. La date de fin, elle, est `user.pacte_jusqua` | `EXCLUDE` |
| `cosmetique` | tenues et titres | contenu : **versionné** |
| `cosmetique_joueur` | ce qu'un joueur possède | `EXCLUDE` |
| `paiement_evenement` | id d'événement prestataire, index UNIQUE (idempotence) | `EXCLUDE` |

Les six tables joueur entrent dans `scripts/content-dump.sh` **avant** la première migration :
une fuite mettrait des paiements dans git.

### 5.2 Services

- `EnergieService` (existe) : unique débit de PA et unique règle de régénération ; y ajouter le cap
  et le débit horaire propres à un joueur.
- `LucioleService` : unique point de mutation du solde, écrit le mouvement dans la même
  transaction, ne flushe pas (patron `SacService`).
- `BoutiqueService` : machine à états de l'achat (verrou utilisateur, prix relu en base, limite,
  garde de tête, débit, effet). Le client envoie un code d'article, **jamais un montant**.
- `PacteService` et `GardeRobeService` (existent) : date de fin du Pacte, cosmétiques possédés et portés.
- `PaiementService` : interface `PrestatairePaiement` ; crédite uniquement sur **webhook signé**,
  jamais sur le retour navigateur. Remboursement ou litige : reprise, solde éventuellement
  négatif, boutique bloquée, le jeu reste ouvert.

⚠️ **`evenement_jeu` n'est pas la comptabilité** : `JournalService` avale ses erreurs et purge à
90 jours. On y ajoute `BOUTIQUE_ACHAT` pour l'historique, mais la vérité est dans
`luciole_mouvement` et `boutique_commande`, jamais purgées. `montant_or` y reste à 0, sinon le
tableau de bord lirait des lucioles comme de l'or.

⚠️ `RegenPointsCommand` est un UPDATE de masse : joindre `abonnement` dans le SQL, sans boucle PHP.

### 5.3 API et écrans

`GET /api/boutique`, `POST /api/boutique/acheter`, `POST /api/boutique/recharge` (renvoie l'URL de
paiement hébergée), `POST /api/boutique/resilier`, et `POST /api/paiement/webhook` en
`PUBLIC_ACCESS`, placé **avant** `^/api` dans `security.yaml`. Admin : `/api/admin/boutique/*`.

Web : entrée « Boutique » du `SideMenu`, `useModal()` + `ModalShell`, sans slice Redux (patron
hôtel des ventes) ; rail Énergie / Pacte / Tenues / Guilde, prix en lucioles **et** en euros,
aperçu de la tenue sur le personnage, historique. Aucun compte à rebours de promotion, aucune
fenêtre ouverte d'office quand les PA tombent à 0. Mobile : écran paysage rail + contenu.

Le numéro de carte ne passe jamais par notre serveur : page hébergée par le prestataire.

## 6. Paiement, droit, stores

À faire relire par un juriste ou un comptable ; ce qui suit oriente la conception.

- **Prestataire** : un *merchant of record* (Paddle, ou Stripe Managed Payments) vend à notre
  place et gère la TVA européenne. Paddle est annoncé à 5 % + 0,50 $, Stripe Managed Payments à
  environ 6,4 % + 0,30 $. Vérifier l'éligibilité d'une monnaie de jeu avant de coder.
- **Principes CPC de l'UE (mars 2025, non contraignants)** : prix réels affichés, pas de
  multiplication de monnaies, rétractation sur la monnaie non dépensée. §3 en découle.
- **Digital Fairness Act : proposition du 10/11/2026, pas encore une loi.** Si un jeu s'adresse à
  des mineurs (ou est connu pour être joué par eux), elle interdirait les achats *pay-to-progress*
  et couperait la monnaie payante par défaut. **Les fioles et les PA du Pacte sont directement
  visés.** D'où : date de naissance à l'inscription, achats réservés aux 18 ans et plus, et un
  catalogue qui tient debout sans l'énergie (familles désactivables par `actif`).
- **France** : résiliation en ligne en trois clics, rappel avant reconduction, accord exprès à
  l'exécution immédiate, CGV, mentions légales, médiateur, fonction de rétractation en ligne
  (en vigueur depuis le 19/06/2026, périmètre exact à confirmer).
- **iOS et Android** : la règle Apple 3.1.3(b) autorise à utiliser dans l'app ce qui a été acheté
  sur le web **à condition de le vendre aussi en achat intégré**. Publier l'app avec la boutique
  web seule expose à un refus : soit achat intégré, soit pas de distribution store avant le lot 4.

## 7. Lots

| Lot | Contenu | Fini quand |
|---|---|---|
| **0** ✅ | `EnergieService`, PA vérifiés en PvE et sur soi, XP liée au combat, courbe, cap non destructeur | livré le 25/11/2026 |
| **1** ✅ | Lucioles, catalogue, limites, boutique web, admin ; crédit **manuel** par l'admin | livré le 25/11/2026 (sans la quête hebdomadaire de lucioles : les quêtes du jeu sont uniques) |
| **2** ✅ | Pacte (payable en lucioles), tenues, titres | livré le 25/11/2026 |
| **3a** ✅ | Vérification d'email, mot de passe oublié, âge | livré le 25/11/2026 |
| **3b** | Paiement réel, en bac à sable puis réel | webhook rejoué deux fois = un seul crédit |
| **4** | Mobile : écran et achat intégré | |
| **5** | Banquet, cadeaux, Repos, chronique | |

Les lots 0 à 2 ne demandent ni société, ni contrat, ni prestataire.

## 8. Décisions à prendre

1. Plafond ×1,31 : plus strict (×1,2, Pacte sans fioles) ou plus large ?
2. Lucioles gagnables en jeu : recommandé oui.
3. Nom de la monnaie et de l'abonnement.
4. Structure juridique qui encaisse, et âge du public visé.
5. App mobile sur les stores avant ou après la boutique ?
