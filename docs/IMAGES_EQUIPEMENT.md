# Inventaire visuel des équipements

Audit initial du 25 novembre 2026, conservé ci-dessous pour traçabilité. **Import réalisé : voir le bilan actualisé en fin de document.** Périmètre : les images servies par le jeu dans `alcazan-front-prod/public/img/equipement`. Le dossier du backend est alimenté par le montage Docker ; il ne constitue pas un second stock d’images.

## Stock avant import

38 fichiers image sont présents. Six images anciennes sur fond clair sont à retirer selon la direction artistique demandée. Les 32 fichiers restants représentent environ 30 illustrations différentes : deux capuches de jade sont des doublons exacts ; les deux boucliers royaux sont deux présentations du même dessin.

| Type visuel après retrait des anciennes images | Illustrations différentes | Remarque |
| --- | --- | --- |
| Armes | 8 | Trois arcs, deux bâtons et trois épées ; une épée transparente a un style plus ancien, mais pas de fond blanc |
| Coiffes | 13 | La capuche du Bosquet Profond est actuellement rangée dans bras-droit |
| Protections secondaires | 2 | Un bouclier royal et une paire de gants ; pas de carquois ou de grimoire |
| Corps | 2 | Deux armures ; pas de véritable robe ou tunique de moine |
| Jambes | 2 | Deux modèles de pantalons |
| Pieds | 2 | Bottes de voyage et bottes métalliques |
| Bijoux | 1 | Une chevalière rangée dans cou ; ce n’est pas une illustration de pendentif |
| **Total** | **30** | Hors les six illustrations anciennes à retirer |

Le stock permet de réutiliser quelques visuels, mais pas d’illustrer les quatre classes avec des silhouettes cohérentes sur tous les emplacements. Le manque concerne surtout les vêtements de sorcier et de moine, les bijoux et les mains secondaires. Les 52 familles proposées dans le document de conception ne correspondent pas à 52 sets illustrés disponibles.

## Anciennes images à retirer

Ces six illustrations ont été examinées visuellement : petit dessin ancien, fond bleu très pâle ou blanc, cadre beige. Leur retrait doit inclure le remplacement des références encore utilisées.

| Image | Équipements concernés | Remplacement à prévoir |
| --- | --- | --- |
| `bras-gauche/anneau-fer.png` | Anneau de fer | Illustration d’anneau adaptée à son emplacement |
| `corps/armure-archer-debutant.png` | Armure de l’archer débutant et quatre vestes de départ | Visuels de corps adaptés aux classes |
| `cou/amulette-agilite.png` | Amulette d’agilité et quatre pendentifs de départ | Une véritable amulette ou un pendentif |
| `jambes/pantalon-archer-debutant.jpg` | Pantalon de l’archer débutant | Pantalon moderne disponible ou nouveau visuel |
| `pieds/chaussures-archer-debutant.png` | Chaussures de l’archer débutant | Bottes modernes disponibles ou nouveau visuel |
| `tete/chapeau-archer-debutant.png` | Chapeau de l’archer débutant | Coiffe moderne adaptée |

**14 équipements utilisent encore ces six images.** Elles ne sont pas supprimées à ce stade pour ne pas laisser d’objets sans illustration avant le bilan demandé. Aucun objet de partie ne doit être supprimé pour faire disparaître une image.

## Autres points de rangement

- `capuche-de-la-lueur-de-jade.png` et `capuche-de-la-lueur-de-jade-2.png` sont identiques octet pour octet. La base utilise la version `-2` ; conserver cette référence évite une modification inutile.
- `bouclier-royal-old.png` n’est pas une ancienne image sur fond blanc : le dessin est moderne, présenté sans le même fond que `bouclier-royal.png`. Ne pas décider d’une suppression sur le seul suffixe `old`.
- `bras-droit/capuche-du-bosquet-profond.png` est une coiffe, et l’objet correspondant est lui aussi classé en arme. Corriger ce rangement sera une opération de contenu distincte, avec contrôle des objets déjà portés.
- La chevalière du dossier `cou` et les gants du dossier `bras-gauche` ne remplacent pas visuellement un pendentif ou un grimoire simplement parce qu’ils occupent un dossier utilisable.

## Ordre de réalisation

1. Choisir ou créer les illustrations manquantes, en priorité celles qui remplacent les six anciennes images utilisées.
2. Sauvegarder les anciennes images et le contenu de la base.
3. Mettre à jour les références des équipements et les scripts d’installation qui citent ces noms de fichiers.
4. Retirer les six fichiers anciens des ressources servies ; vérifier l’absence de référence cassée.
5. Créer les nouveaux équipements avec les visuels disponibles, sans les distribuer ni les placer en boutique par défaut tant que les limites d’armure PvE du document de conception ne sont pas traitées.
6. Exporter les changements de contenu avec `scripts/content-dump.sh`.

Planche d’inspection : `output/qa/equipement-audit/planche.png`. L’audit n’a modifié ni la base, ni les images existantes, ni les objets.

## Import effectué — equipement-001

Les 22 archives fournies donnent 965 images après choix prioritaire du dossier avec fond.
50 grimoires sont des doublons exacts : **915 illustrations uniques** sont utilisées,
dont 32 pour des équipements déjà présents et **883 pour de nouveaux équipements**.
Le catalogue compte désormais **924 équipements**. Tous leurs fichiers sont présents.

Les six anciens fichiers listés ci-dessus ont été retirés après remplacement de leurs
références et sauvegarde locale dans `backups/anciennes-images-equipement-20261125.tar.gz`.
26 objets ont changé d’illustration (dont les variantes des tenues de départ), sans
modification de leurs caractéristiques. La Capuche du Bosquet Profond, non portée, a
été replacée en tête. Les inventaires n’ont pas été modifiés.

Les versions `background` ont toujours été choisies lorsqu’elles existaient. Les PNG
sans variante avec fond sont conservés tels quels. Aucun détourage ni agrandissement.

Les anneaux et gants occupent la main secondaire ; les pendentifs le cou ; les
boucles d’oreilles la tête, faute d’emplacement dédié. Les gourdes et fioles classées
en équipement sont des accessoires rituels, sans effet de consommation. Ces choix
utilisent les sept emplacements existants et ne créent pas de nouvelle mécanique.

[Catalogue détaillé](EQUIPEMENTS_LOT_001.md) · [Manifeste et identifiants](../seeds/lots/equipement-001.json).
Le nouvel import ne distribue aucun objet : ni butin, ni boutique, ni récompense ajoutés.
Les objets historiques gardent leur distribution. L’armure PvE reste à harmoniser
avant de rendre les nouveaux équipements obtenables.
