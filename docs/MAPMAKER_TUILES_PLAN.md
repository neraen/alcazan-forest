# Éditeur de décor dans le MapMaker — plan (28/11/2026)

Objectif : peindre les cartes **dans l'administration du jeu**, avec les tilesets RPG Maker,
au lieu de les dessiner dans RPG Maker puis d'en déposer une capture. RPG Maker ne servirait
plus qu'à une chose : fournir les tilesets.

## 1. État des lieux (constaté, pas supposé)

- **Une carte du jeu = une image fixe + une grille de 24×16 cases** (`carte_carreau`,
  14 592 lignes = 38 cartes × 384 cases). Le décor n'existe qu'en PNG ; les collisions sont
  peintes À LA MAIN par l'outil « Ajouter une collision » du MapMaker (`is_usable`), sans
  rapport avec ce que montre l'image.
- **Les fonds sont des captures RPG Maker agrandies** : 1296×864 (tuile de 48 px affichée à
  54 px), plusieurs recadrées à la main (1294, 1295 px de large, 866 de haut).
- **Les fonds sont EMBARQUÉS dans le bundle web** : `src/img/map/<id>.png`, listés au build
  par `require.context` (`components/map/imageCarte.js`). Une carte peinte après un build
  n'apparaît qu'au déploiement suivant. Le mobile les embarque aussi (`core/mapBackgrounds.ts`,
  avec un repli réseau sur `public/img/map/`).
- **Les sources RPG Maker existent et sont exploitables** :
  - `~/Documents/RMMZ/Project1` (MZ 1.10) : 41 cartes, dont 39 en **24×16** (les deux autres :
    52×40 et 17×13), 12+ tilesets, ~163 images dans `img/tilesets` ;
  - `~/Documents/RPGMV/Project1` (MV) : 40 cartes, 18 tilesets, fichiers resauvés le 22/11.
  - Chaque `MapXXX.json` porte `data` = 6 couches × 24 × 16 = 2 304 ids de tuiles.
    **Aucune carte n'utilise de parallaxe** et **un seul événement** existe (Suncho2, n° 18) :
    le décor est donc ENTIÈREMENT dans les tuiles, et un import rendra la carte complète.
  - `Tilesets.json` porte les images (A1…E) et les **drapeaux de passage** de chaque tuile.

## 2. Principe

```
tilesets RPG Maker ──import──▶ tileset (base)        ┐
MapXXX.json ─────────import──▶ decor_carte (base) ───┼─▶ moteur de rendu JS ─▶ PNG du fond
éditeur (admin) ─────peint───▶ decor_carte           ┘                       (ce que lit le jeu)
                                     │
                                     └─▶ collisions DÉDUITES (proposées, jamais imposées)
```

**Le jeu ne change pas** : il lit toujours un PNG par carte. Le décor en tuiles est la
SOURCE ; le PNG en est un PRODUIT DÉRIVÉ, régénérable à volonté.

## 3. Invariants (à reporter dans CLAUDE.md à la livraison)

1. **`DecorCarteService` est l'UNIQUE écrivain de `decor_carte`** (il ouvre sa transaction,
   verrou optimiste par `version` → 409 avec l'état frais, patron `EchangeService`).
2. **Le format des couches EST celui de RPG Maker** : tableau plat de `6 × hauteur × largeur`
   entiers, index `(z × hauteur + y) × largeur + x` ; z 0–3 = tuiles, z 4 = ombres, z 5 =
   régions. Ne pas inventer de format : c'est ce qui rend l'import trivial et permet de
   comparer le rendu à RPG Maker.
3. **Le PNG est dérivé, jamais édité** : on ne retouche plus un fond à la main. Une
   retouche doit passer par les tuiles, sinon la prochaine régénération l'efface.
4. **Taille fixée à 24×16** : c'est la grille du jeu. Le service refuse toute autre taille.
5. **Les collisions déduites ne s'écrivent JAMAIS toutes seules** : un enregistrement du
   décor ne touche pas à `carte_carreau`. L'application est une action explicite, avec un
   aperçu des différences (lot 5).
6. **Les tilesets ne sont pas publics** : servis par un endpoint ROLE_ADMIN, jamais depuis
   `public/`. Le joueur ne voit que les fonds aplatis, comme aujourd'hui. Les planches
   complètes ne doivent pas devenir téléchargeables par tous (cf. licences, lot 0).
7. **`tileset` et `decor_carte` sont du CONTENU** : ils partent dans le seed (hors liste
   noire de `content-dump.sh`), et chaque modification se termine par
   `./scripts/content-dump.sh`. Ids stables (un `decor_carte` cite un `tileset.id`).

## 4. Lots

### Lot 0 — Décisions et inventaire (sans code) — ✅ 28/11/2026 (doc §44), sauf licences

- **Choisir le projet source** : MZ ou MV ? Les deux ont les mêmes cartes, à une près, mais
  pas les mêmes tilesets (12 contre 18). Il faut retenir celui qui contient la VERSION
  RETENUE de chaque carte.
- **Table de correspondance carte du jeu ↔ carte RPG Maker** : les noms ne coïncident pas
  (« limuren - centre » ↔ carte 3 « Limuren - centre », « medie … » ↔ Freiwill…). À établir
  à la main dans `seeds/decor-correspondance.json` ; les cartes du jeu sans source (s'il y en
  a) gardent leur PNG actuel.
- **Licences, tileset par tileset** : RTP officiel, DLC officiels (le suffixe `_mvt` semble
  correspondre à un pack officiel, à confirmer), packs tiers (`TileE-…`, `harpy_…`), et
  **`pnghut_tile-based-video-game-…`**, une image récupérée sur un site d'images, dont
  l'origine est inconnue : l'écarter ou la remplacer.
- Vérifier le seul événement de Suncho2 (s'il fait partie du décor, l'intégrer à la main
  dans les tuiles).

### Lot 1 — Fonds servis par URL — ✅ 28/11/2026 (doc §43)

- Déplacer les 38 PNG de `src/img/map/` vers `public/img/map/` ; nouvelle collection
  `CollectionImage::CARTE` (dossier `map`, PNG seul) ; montage docker-compose ; ajouter
  `map` à la règle `location ~ ^/img/(…)/` de `deploy/coolify/web.conf`.
  ⚠️ Au passage : `consommables` est ABSENT de cette règle alors que c'est une collection
  uploadable. En production, une icône de consommable déposée par l'admin tombe donc sur le
  `location /` et ne se charge pas. À corriger dans le même lot.
- `fondCarte(id)` → `url(/img/map/<id>.png?v=<version>)`. Un fond absent ne fait plus planter
  le rendu (une `background-image` en 404 n'affiche simplement rien) : la garde par
  `require.context` disparaît. L'atlas (« Fond à peindre ») reçoit `aUnFond` du serveur
  (`MondeAtlasService`, test d'existence du fichier).
- `carte.fond_version` (entier) : incrémenté à chaque export, transmis avec la carte. Il sert
  à contourner le cache du navigateur **et** au mobile : la table embarquée garde la version
  de la release, et l'app passe par le réseau quand la version serveur diffère (sinon une
  carte repeinte resterait l'ancienne jusqu'à la release suivante).

### Lot 2 — Modèle et import — ✅ 28/11/2026 (doc §44)

- Tables `tileset` (`id`, `nom`, `mode`, `images` JSON des 9 emplacements A1…E, `drapeaux`
  JSON) et `decor_carte` (`carte_id` UNIQUE, `tileset_id`, `couches` JSON, `version`,
  `modifie_le`). Migration dev ET `chusei_test` en même temps.
- Images des tilesets **dans le dépôt back** (`assets/tilesets/`, hors `public/`), limitées à
  celles qu'utilise au moins un tileset retenu : la synchronisation entre machines doit
  passer par git, comme le seed.
- Commande `app:decor:importer-rpgmaker <dossier> --correspondance=<json> [--dry-run]` :
  importe `Tilesets.json` (images + drapeaux) puis les couches des cartes correspondantes.
  Rapport ligne par ligne (patron `EquipementCsvImporter`) : une carte fautive est sautée,
  pas bloquante.
- Endpoint `GET /api/admin/decor/tilesets/{id}/{emplacement}` (ROLE_ADMIN) qui sert l'image.

### Lot 3 — Moteur de rendu — ✅ 28/11/2026 (doc §45.1, identique au pixel près)

Module JS **pur**, sans React (`src/administration/decor/moteur/`), utilisé par l'aperçu de
l'éditeur ET par l'export. Il dessine sur un `<canvas>` de 1152×768 (48 px natifs, sans
rééchantillonnage : plus net et plus léger que les captures actuelles ; le jeu affiche déjà
en `background-size: contain`).

À réimplémenter (comportement de RPG Maker MZ, plages d'ids connues) :
- B–E (0–1023) et A5 (1536–1663) : simples copies de 48×48 ;
- autotiles de sol A2 (et A1 hors cascades) : 47 formes, composées de **quarts de tuile** à
  partir d'une table de correspondance ;
- murs et toits A3/A4 : table différente (formes de mur) ;
- cascades A1 : troisième table ; animation → **première image seulement** (les fonds actuels
  sont déjà figés, donc rien de perdu) ;
- couche d'ombres (z 4) : quarts de tuile en noir semi-transparent.

**Critère de sortie** : chaque carte importée, rendue par le moteur, est indiscernable de la
même carte dans RPG Maker. Écran de comparaison côte à côte dans l'admin (rendu ↔ PNG
actuel), et tests Jest sur les tables d'autotiles (les 47 formes, voisinages aux bords).
Si une forme d'A3/A4 résiste, ce lot peut sortir sans les murs et les traiter à part.

### Lot 4 — L'éditeur — ✅ 28/11/2026 (doc §45.2)

Onglet **« Décor »** du MapMaker (`?carte=<id>`, donc ouvrable depuis l'atlas), à côté des
outils de cases existants qui ne changent pas.
- Palette du tileset par onglets A–E, sélection d'une tuile ou d'un rectangle de tuiles.
- Outils : pinceau, rectangle, pot de peinture, pipette, gomme ; couches 1–4 (choix explicite
  ou automatique à la RPG Maker), ombres posées automatiquement au pied des murs.
- Annuler / rétablir (pile locale), grille, zoom, superposition EN LECTURE des cases de jeu
  (collisions, passages, PNJ, interactions), pour peindre en voyant la jouabilité.
- Enregistrer = `POST /api/admin/decor/{carte}` (couches + `version`), puis export du PNG
  (rendu canvas → `ImageUploader`, collection `CARTE`) et incrément de `fond_version`.
- Bouton « Régénérer les fonds » par tileset : après le remplacement d'une image de tileset,
  rien ne change en jeu tant que les PNG ne sont pas régénérés. L'écran liste les cartes
  concernées.
- Formulaire : `onSubmit` + `preventDefault` (doc §15.1).

### Lot 5 — Collisions déduites du décor — ✅ 28/11/2026 (doc §45.3, + réglage des passages par tileset)

- `DecorCollisionService` (PHP, lecture pure) : règle de passage de RPG Maker, de la couche la
  plus haute vers la plus basse ; une tuile « étoile » (dessus, drapeau `0x10`) est ignorée,
  la première tuile qui tranche décide. Une case est bloquante si elle est fermée dans les
  quatre directions (le jeu ne connaît pas le passage directionnel).
- L'éditeur affiche les **différences** avec `is_usable` actuel ; « Appliquer » écrit via
  `MapCaseEditorService`, en sautant les cases porteuses d'un passage, d'un PNJ, d'une
  interaction ou d'un boss (leur `is_usable` a une autre raison d'être).

### Lots optionnels (après usage réel)

- **Couche « dessus »** : les tuiles étoile (cimes d'arbres, toits) exportées dans un second
  PNG dessiné PAR-DESSUS les personnages. C'est un vrai gain visuel, mais ça touche `Map.jsx`
  et `MapCanvas` mobile, donc hors du périmètre initial.
- ✅ **« Prolonger » avec décor** (doc §45.4) : une carte créée depuis l'atlas reçoit un décor vierge (sol
  du tileset choisi) au lieu de « Fond à peindre ».

## 5. Ordre conseillé et points d'attention

Lot 0 → 1 → 2 → 3 → 4 → 5. Le lot 1 peut partir tout de suite (il règle déjà le
« redéployer pour voir une carte »). Le lot 3 est le seul à risque technique : le
valider sur 3 cartes variées (extérieur à eau et falaises, intérieur à murs, donjon) avant
d'écrire l'éditeur.

- Mode « monde » des tilesets (`mode 0`, « Zone commune ») : A1/A2 n'y ont pas la même
  disposition. Une seule carte l'utilise : vérifier laquelle au lot 0 avant de le prendre en
  charge.
- Tant que le lot 5 n'est pas appliqué, une carte repeinte peut contredire ses collisions :
  l'aperçu en superposition du lot 4 est là pour le voir.
- Taille du seed : 38 × 2 304 entiers, négligeable.
