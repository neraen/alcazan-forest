# Équipements — lot 001

22 archives, 915 images uniques, 883 nouveaux équipements. Les versions avec fond sont prioritaires.

## Attribution et équilibrage

Les silhouettes et les matériaux guident la classe et l’emplacement : métal lourd pour le guerrier, cuir et armes de tir pour l’archer, robes et catalyseurs pour le sorcier, tenues souples et armes rituelles pour le moine. Les dagues ordinaires et petits boucliers sont aussi compatibles avec le guerrier.

Les sept emplacements actuels sont conservés. Gants, anneaux, livres et boucliers occupent la main secondaire et se remplacent donc mutuellement. Les boucles d’oreilles occupent la tête, les pendentifs le cou. Les objets rituels ne confèrent aucun effet de consommation.

Niveaux 5 à 200, cinq raretés. Le budget de caractéristiques suit le document [Panoplies](PANOPLIES_CLASSES.md) : partie entière de 5 × niveau × coefficient de rareté, puis répartition entre les sept emplacements. Chaque objet utilise uniquement la part de son emplacement. Les jambes et les pieds ont au moins +1 constitution ; les armes n’en ont pas. L’armure est financée séparément. Les orientations offensives, polyvalentes et défensives modifient les proportions à budget constant.

Les regroupements visuels complets disponibles sont conservés : maraudeur ocre niveau 10 commun, maraudeur sombre niveau 50 rare ; cuivre niveau 20 commun, cuivre orné niveau 75 rare ; nervures d’or niveau 50 rare, spirale sylvestre niveau 125 épique. La majorité des packs proposent des pièces indépendantes : ce lot ne prétend pas illustrer toutes les panoplies théoriques du document.

**État : catalogue admin uniquement.** Aucun nouveau butin, achat ou récompense n’est ajouté. Les réductions d’armure du document concernent sa formule de référence ; les ripostes PvE utilisent encore une autre formule. Les classes et niveaux sont renseignés dans le catalogue, mais le service d’équipement actuel ne contrôle pas encore toutes ces restrictions. Aucun calcul de combat, notamment le −20 de concentration, n’est modifié.

Prix provisoires : achat = arrondi(niveau² × (0,4 + 0,3 × rang de rareté) × poids commercial), minimum 10 PO ; poids 1 arme, 0,8 corps, 0,6 jambes, 0,4 autres ; revente = partie entière du quart. Aucune boutique n’est approvisionnée par cet import.


## Rééquilibrage du 26 novembre 2026 — révision 2

**883 fiches revues, 851 répartitions modifiées, 210 pièces avec de la chance.** Les
budgets de caractéristiques, les niveaux, raretés, prix et points d’armure restent
inchangés. La chance prend une part du budget : elle ne s’ajoute jamais gratuitement.
Les 32 visuels réutilisés pour des objets historiques restent hors de ce rééquilibrage.

| Famille | Choix proposés |
| --- | --- |
| Arcs | Dextérité dominante : tir puissant, précis, audacieux ou avec chance |
| Arbalètes | Force et dextérité proches : régularité, patience ou chance |
| Dagues et lames | Précision, puissance mesurée ou chance |
| Armes lourdes | Force dominante, avec une vraie part de dextérité |
| Armes d’hast | Allonge maîtrisée, percée ou garde précise |
| Bâtons de feu | Intelligence dominante, concentration moins sacrifiée |
| Bâtons de glace ou d’eau | Concentration renforcée, puissance maximale réduite |
| Cristaux et autres catalyseurs | Équilibre, maîtrise ou chance |
| Armes de moine | Soutien par la concentration, frappe par l’intelligence ou pratique mixte |
| Protections | Attaque protégée, régularité, endurance ou chance ; rempart pour le guerrier |
| Bijoux | Puissance, équilibre ou chance |

Les profils expriment des compromis importants avant les petites variations entre
pièces. À partir du niveau 50, les répétitions exactes de bonus à classe, emplacement,
niveau et rareté identiques passent de 326 à 15. À bas niveau, le petit nombre de
points entiers empêche de rendre chaque objet distinct sans déformer les budgets.
Les jambes et pieds conservent au moins +1 constitution ; les armes n’en ont pas.

### Exemples de niveau 75 rare

| Objet | Avant | Après |
| --- | --- | --- |
| Arc du Croissant ardent | 51 DEX, 5 FOR | 41 DEX, 15 FOR |
| Arbalète du Bois argenté | 51 DEX, 5 FOR | 27 DEX, 29 FOR |
| Bâton des Cristaux flottants | 54 INT, 2 CONC | 28 INT, 17 CONC, 11 CHA |
| Bâton des Cercles de givre | 54 INT, 2 CONC | 22 INT, 34 CONC |

Il s’agit d’une réduction des concentrations extrêmes dans la caractéristique de
puissance, pas d’un nerf uniforme des dégâts moyens : déplacer des points vers la
caractéristique secondaire peut remonter les mauvais tirages. La formule des sorts,
y compris son −20, reste inchangée. Le comportement exact dépend du sort et du build
complet, pas de la seule arme.

**Chance désormais active (26/11/2026) :** elle améliore légèrement les chances de
critique et de butin. Les critiques multiplient les dégâts par 1,25, avec 1 % de base
et un plafond de 5 % ; l’équilibre du sort apporte au plus 0,5 point supplémentaire.
Le butin gagne au plus 10 % de sa probabilité de base, avec rendement décroissant.
Voir les formules et le périmètre dans [DOCUMENTATION.md](../DOCUMENTATION.md#chance-et-coups-critiques--26-novembre-2026).
Les descriptions et bonus des objets restent inchangés.

[Plan avant/après](../seeds/lots/equipement-001-equilibrage-v2.json). Les descriptions
et le tableau ci-dessous reflètent la révision 2. Les bonus des personnages portant
les objets modifiés sont recalculés par `EquipementEquipeService::recalculerBonus`,
sans échange ni duplication d’équipement.

## Nouveaux équipements

| ID | Visuel source | Nom | Classe principale | Emplacement | Niveau | Rareté | Bonus |
| --- | --- | --- | --- | --- | --- | --- | --- |
| 92 | p01-001 | Anneau de la Pointe violette | Sorcier | Main secondaire | 30 | Peu commun | +2 INT, +2 CONC, +2 CONST, +1 CHA, +13 ARM |
| 93 | p01-002 | Anneau du Rubis taillé | Sorcier | Main secondaire | 75 | Rare | +6 INT, +10 CONC, +6 CONST, +13 ARM |
| 94 | p01-003 | Anneau de la Perle azurée | Sorcier | Main secondaire | 75 | Rare | +8 INT, +6 CONC, +4 CONST, +4 CHA, +13 ARM |
| 95 | p01-004 | Anneau de la Pierre vive | Guerrier | Main secondaire | 30 | Peu commun | +2 FOR, +2 DEX, +2 CONST, +1 CHA, +78 ARM |
| 96 | p01-005 | Anneau de la Fleur d’améthyste | Sorcier | Main secondaire | 75 | Rare | +7 INT, +9 CONC, +6 CONST, +13 ARM |
| 97 | p01-006 | Anneau du Sceau sylvestre | Guerrier | Main secondaire | 30 | Peu commun | +4 FOR, +1 DEX, +2 CONST, +78 ARM |
| 98 | p01-007 | Anneau de la Lune ronde | Moine | Main secondaire | 125 | Épique | +22 CONC, +9 INT, +13 CONST, +30 ARM |
| 99 | p01-008 | Anneau du Serpent doré | Guerrier | Main secondaire | 75 | Rare | +12 FOR, +5 DEX, +5 CONST, +80 ARM |
| 100 | p01-009 | Anneau de la Flamme captive | Guerrier | Main secondaire | 125 | Épique | +15 FOR, +9 DEX, +11 CONST, +9 CHA, +82 ARM |
| 101 | p01-010 | Anneau des Sillons d’argent | Guerrier | Main secondaire | 75 | Rare | +7 FOR, +5 DEX, +6 CONST, +4 CHA, +80 ARM |
| 102 | p01-011 | Anneau des Trois triangles | Guerrier | Main secondaire | 30 | Peu commun | +3 FOR, +1 DEX, +2 CONST, +1 CHA, +78 ARM |
| 103 | p01-012 | Anneau de l’Émeraude carrée | Archer | Main secondaire | 75 | Rare | +8 DEX, +5 FOR, +5 CONST, +4 CHA, +23 ARM |
| 104 | p01-013 | Anneau de la Feuille d’or | Guerrier | Main secondaire | 75 | Rare | +7 FOR, +6 DEX, +5 CONST, +4 CHA, +80 ARM |
| 105 | p01-014 | Anneau des Éclats pourpres | Guerrier | Main secondaire | 125 | Épique | +15 FOR, +14 DEX, +15 CONST, +82 ARM |
| 106 | p01-015 | Chevalière du Sceau bleu | Guerrier | Main secondaire | 30 | Peu commun | +3 FOR, +2 DEX, +2 CONST, +78 ARM |
| 107 | p01-016 | Chevalière de l’Étoile verte | Archer | Main secondaire | 30 | Peu commun | +3 DEX, +2 FOR, +1 CONST, +1 CHA, +23 ARM |
| 108 | p01-018 | Médaillon du Soleil d’améthyste | Sorcier | Cou | 75 | Rare | +13 INT, +9 CONC |
| 109 | p01-019 | Pendentif des Trois perles | Moine | Cou | 75 | Rare | +10 CONC, +12 INT |
| 110 | p01-020 | Collier des Feuilles suspendues | Guerrier | Cou | 30 | Peu commun | +3 FOR, +4 DEX |
| 111 | p01-021 | Collier des Cinq saphirs | Guerrier | Cou | 30 | Peu commun | +3 FOR, +4 DEX |
| 112 | p01-022 | Pendentif des Triangles enlacés | Guerrier | Cou | 30 | Peu commun | +4 FOR, +3 DEX |
| 113 | p01-023 | Collier des Émeraudes rondes | Archer | Cou | 75 | Rare | +8 DEX, +7 FOR, +7 CHA |
| 114 | p01-024 | Collier de la Nuit bleue | Guerrier | Cou | 30 | Peu commun | +4 FOR, +3 DEX |
| 115 | p01-025 | Collier des Cercles pourpres | Guerrier | Cou | 30 | Peu commun | +3 FOR, +2 DEX, +2 CHA |
| 116 | p01-026 | Pendentif des Plumes vives | Guerrier | Cou | 75 | Rare | +11 FOR, +7 DEX, +4 CHA |
| 117 | p01-027 | Pendentif de la Sève captive | Guerrier | Cou | 30 | Peu commun | +4 FOR, +3 DEX |
| 118 | p01-028 | Collier du Crâne rubis | Sorcier | Cou | 75 | Rare | +12 INT, +6 CONC, +4 CHA |
| 119 | p01-030 | Pendentif du Rameau vert | Archer | Cou | 30 | Peu commun | +4 DEX, +2 FOR, +1 CHA |
| 120 | p01-031 | Collier des Crocs d’ivoire | Moine | Cou | 75 | Rare | +11 CONC, +7 INT, +4 CHA |
| 121 | p01-032 | Collier du Prisme bleu | Guerrier | Cou | 125 | Épique | +29 FOR, +15 DEX |
| 122 | p01-033 | Pendentif de l’Ambre rond | Guerrier | Cou | 30 | Peu commun | +4 FOR, +3 DEX |
| 123 | p01-034 | Boucles des Cabochons bleus | Guerrier | Tête | 30 | Peu commun | +2 FOR, +2 DEX, +2 CONST, +2 CHA, +68 ARM |
| 124 | p01-035 | Boucles des Anneaux sombres | Guerrier | Tête | 30 | Peu commun | +3 FOR, +2 DEX, +2 CONST, +1 CHA, +68 ARM |
| 125 | p01-036 | Boucles des Losanges de bronze | Guerrier | Tête | 30 | Peu commun | +3 FOR, +2 DEX, +3 CONST, +68 ARM |
| 126 | p01-037 | Boucles des Yeux azurés | Sorcier | Tête | 30 | Peu commun | +2 INT, +2 CONC, +2 CONST, +2 CHA, +11 ARM |
| 127 | p01-038 | Boucles des Croissants étoilés | Guerrier | Tête | 30 | Peu commun | +3 FOR, +1 DEX, +2 CONST, +2 CHA, +68 ARM |
| 128 | p01-039 | Boucles des Larmes claires | Guerrier | Tête | 30 | Peu commun | +2 FOR, +2 DEX, +2 CONST, +2 CHA, +68 ARM |
| 129 | p01-040 | Boucles des Perles cramoisies | Moine | Tête | 75 | Rare | +8 CONC, +6 INT, +5 CONST, +4 CHA, +26 ARM |
| 130 | p01-041 | Boucles des Gouttes violettes | Sorcier | Tête | 30 | Peu commun | +3 INT, +3 CONC, +2 CONST, +11 ARM |
| 131 | p01-042 | Boucles des Feuilles d’émeraude | Archer | Tête | 75 | Rare | +8 DEX, +6 FOR, +5 CONST, +4 CHA, +21 ARM |
| 132 | p01-043 | Boucles des Perles nacrées | Moine | Tête | 75 | Rare | +7 CONC, +6 INT, +5 CONST, +5 CHA, +26 ARM |
| 133 | p01-044 | Boucles des Gouttes océanes | Guerrier | Tête | 30 | Peu commun | +2 FOR, +2 DEX, +2 CONST, +2 CHA, +68 ARM |
| 134 | p01-045 | Boucles des Carrés de rubis | Sorcier | Tête | 75 | Rare | +12 INT, +5 CONC, +6 CONST, +11 ARM |
| 135 | p01-046 | Boucles des Cercles de jade | Archer | Tête | 75 | Rare | +7 DEX, +6 FOR, +5 CONST, +5 CHA, +21 ARM |
| 136 | p01-047 | Boucle des Plumes nocturnes | Guerrier | Tête | 75 | Rare | +12 FOR, +5 DEX, +6 CONST, +70 ARM |
| 137 | p01-048 | Boucles des Cercles d’or | Guerrier | Tête | 75 | Rare | +8 FOR, +7 DEX, +8 CONST, +70 ARM |
| 138 | p01-049 | Boucles des Pierres du crépuscule | Guerrier | Tête | 30 | Peu commun | +2 FOR, +2 DEX, +2 CONST, +2 CHA, +68 ARM |
| 139 | p01-050 | Boucles des Perles gravées | Moine | Tête | 75 | Rare | +7 CONC, +7 INT, +5 CONST, +4 CHA, +26 ARM |
| 140 | p02-001 | Anneau du Ruban mauve | Guerrier | Main secondaire | 30 | Peu commun | +3 FOR, +2 DEX, +2 CONST, +78 ARM |
| 141 | p02-002 | Anneau du Disque ardent | Sorcier | Main secondaire | 30 | Peu commun | +4 INT, +1 CONC, +2 CONST, +13 ARM |
| 142 | p02-003 | Chevalière du Verre bleu | Archer | Main secondaire | 30 | Peu commun | +4 DEX, +1 FOR, +2 CONST, +23 ARM |
| 143 | p02-004 | Anneau de l’Orage violet | Sorcier | Main secondaire | 30 | Peu commun | +3 INT, +2 CONC, +2 CONST, +13 ARM |
| 144 | p02-005 | Anneau des Cornes de jade | Moine | Main secondaire | 75 | Rare | +8 CONC, +6 INT, +4 CONST, +4 CHA, +29 ARM |
| 145 | p02-006 | Anneau de l’Émeraude quadrillée | Guerrier | Main secondaire | 75 | Rare | +8 FOR, +6 DEX, +8 CONST, +80 ARM |
| 146 | p02-007 | Anneau des Sept cercles | Sorcier | Main secondaire | 30 | Peu commun | +3 INT, +2 CONC, +2 CONST, +13 ARM |
| 147 | p02-008 | Anneau du Cabochon turquoise | Moine | Main secondaire | 30 | Peu commun | +2 CONC, +2 INT, +2 CONST, +1 CHA, +28 ARM |
| 148 | p02-009 | Anneau des Runes orangées | Archer | Main secondaire | 125 | Épique | +24 DEX, +9 FOR, +11 CONST, +30 ARM |
| 149 | p02-010 | Anneau du Petit crâne | Guerrier | Main secondaire | 30 | Peu commun | +2 FOR, +2 DEX, +2 CONST, +1 CHA, +78 ARM |
| 150 | p03-002 | Arc de la Branche vive | Archer | Arme | 10 | Commun | +4 DEX, +1 FOR |
| 151 | p03-003 | Arc de la Scie de bois | Archer | Arme | 10 | Commun | +3 DEX, +1 FOR, +1 CHA |
| 152 | p03-004 | Arc des Pointes d’or | Archer | Arme | 20 | Commun | +7 DEX, +2 FOR, +1 CHA |
| 153 | p03-005 | Arc des Ligatures rouges | Archer | Arme | 20 | Commun | +7 DEX, +3 FOR |
| 154 | p03-006 | Arc du Ruban violet | Archer | Arme | 30 | Peu commun | +12 DEX, +7 FOR |
| 155 | p03-007 | Arc du Dragon feuillu | Archer | Arme | 30 | Peu commun | +14 DEX, +5 FOR |
| 156 | p03-008 | Arc des Ailes de glace | Archer | Arme | 50 | Rare | +25 DEX, +8 FOR, +5 CHA |
| 157 | p03-009 | Arc des Cornes violettes | Archer | Arme | 50 | Rare | +28 DEX, +10 FOR |
| 158 | p03-010 | Arc du Croissant ardent | Archer | Arme | 75 | Rare | +41 DEX, +15 FOR |
| 159 | p03-011 | Arc des Vertèbres sèches | Archer | Arme | 30 | Peu commun | +11 DEX, +8 FOR |
| 160 | p03-012 | Arc de la Volute de cuivre | Archer | Arme | 75 | Rare | +36 DEX, +20 FOR |
| 161 | p03-013 | Arc de la Corne verte | Archer | Arme | 50 | Rare | +24 DEX, +9 FOR, +5 CHA |
| 162 | p03-014 | Arc des Crocs nocturnes | Archer | Arme | 100 | Rare | +59 DEX, +16 FOR |
| 163 | p03-015 | Arc des Liens améthyste | Archer | Arme | 75 | Rare | +40 DEX, +16 FOR |
| 164 | p03-016 | Arc du Dragon d’acier | Archer | Arme | 125 | Épique | +70 DEX, +39 FOR |
| 165 | p03-017 | Arc des Pointes écarlates | Archer | Arme | 75 | Rare | +42 DEX, +14 FOR |
| 166 | p03-018 | Arc des Nœuds de jade | Archer | Arme | 100 | Rare | +50 DEX, +16 FOR, +9 CHA |
| 167 | p03-019 | Arc des Boucles d’or | Archer | Arme | 125 | Épique | +77 DEX, +32 FOR |
| 168 | p03-020 | Arc des Plumes du givre | Archer | Arme | 150 | Épique | +81 DEX, +50 FOR |
| 169 | p03-021 | Arc des Épines jaunes | Archer | Arme | 100 | Rare | +52 DEX, +23 FOR |
| 170 | p03-022 | Arc de la Marée bleue | Archer | Arme | 150 | Épique | +103 DEX, +28 FOR |
| 171 | p03-023 | Arc des Traverses d’ivoire | Archer | Arme | 125 | Épique | +73 DEX, +36 FOR |
| 172 | p03-024 | Arc du Soleil d’ambre | Archer | Arme | 175 | Légendaire | +140 DEX, +46 FOR |
| 173 | p03-025 | Arc des Plaques de braise | Archer | Arme | 200 | Légendaire | +134 DEX, +53 FOR, +26 CHA |
| 174 | p03-026 | Arbalète du Bois tendu | Archer | Arme | 5 | Commun | +2 DEX, +1 FOR |
| 175 | p03-027 | Arbalète des Liens forestiers | Archer | Arme | 10 | Commun | +2 DEX, +3 FOR |
| 176 | p03-028 | Arbalète du Charpentier | Archer | Arme | 20 | Commun | +5 DEX, +5 FOR |
| 177 | p03-029 | Arbalète du Point d’or | Archer | Arme | 20 | Commun | +6 DEX, +4 FOR |
| 178 | p03-030 | Arbalète des Cordes croisées | Archer | Arme | 30 | Peu commun | +9 DEX, +8 FOR, +2 CHA |
| 179 | p03-031 | Arbalète du Fer bleui | Archer | Arme | 30 | Peu commun | +9 DEX, +10 FOR |
| 180 | p03-032 | Arbalète des Dents sombres | Archer | Arme | 50 | Rare | +17 DEX, +21 FOR |
| 181 | p03-033 | Arbalète de la Vrille verte | Archer | Arme | 50 | Rare | +18 DEX, +16 FOR, +4 CHA |
| 182 | p03-034 | Arbalète du Bois argenté | Archer | Arme | 75 | Rare | +27 DEX, +29 FOR |
| 183 | p03-035 | Arbalète de la Corne creuse | Archer | Arme | 75 | Rare | +25 DEX, +25 FOR, +6 CHA |
| 184 | p03-036 | Arbalète des Liens ambrés | Archer | Arme | 100 | Rare | +37 DEX, +38 FOR |
| 185 | p03-037 | Arbalète du Croc de givre | Archer | Arme | 100 | Rare | +41 DEX, +34 FOR |
| 186 | p03-038 | Arbalète des Griffes de cuivre | Archer | Arme | 50 | Rare | +19 DEX, +15 FOR, +4 CHA |
| 187 | p03-039 | Arbalète des Rubis sertis | Archer | Arme | 125 | Épique | +51 DEX, +47 FOR, +11 CHA |
| 188 | p03-040 | Arbalète des Branches azurées | Archer | Arme | 75 | Rare | +28 DEX, +28 FOR |
| 189 | p03-041 | Arbalète des Nervures violettes | Archer | Arme | 125 | Épique | +52 DEX, +57 FOR |
| 190 | p03-042 | Arbalète de la Courbe rouge | Archer | Arme | 150 | Épique | +67 DEX, +64 FOR |
| 191 | p03-043 | Arbalète de l’Œil d’opale | Archer | Arme | 100 | Rare | +35 DEX, +40 FOR |
| 192 | p03-044 | Arbalète des Ailes de braise | Archer | Arme | 150 | Épique | +59 DEX, +72 FOR |
| 193 | p03-045 | Arbalète de la Mâchoire dorée | Archer | Arme | 125 | Épique | +60 DEX, +49 FOR |
| 194 | p03-046 | Arbalète du Blason d’argent | Archer | Arme | 175 | Légendaire | +84 DEX, +102 FOR |
| 195 | p03-047 | Arbalète des Plumes noires | Archer | Arme | 150 | Épique | +71 DEX, +60 FOR |
| 196 | p03-048 | Arbalète de la Pointe pourpre | Archer | Arme | 175 | Légendaire | +89 DEX, +78 FOR, +19 CHA |
| 197 | p03-049 | Arbalète des Arabesques de cuivre | Archer | Arme | 200 | Légendaire | +109 DEX, +104 FOR |
| 198 | p03-050 | Arbalète des Deux crochets | Archer | Arme | 200 | Légendaire | +124 DEX, +89 FOR |
| 199 | p04-001 | Kunaïs du Fer brut | Archer | Arme | 30 | Peu commun | +11 DEX, +5 FOR, +3 CHA |
| 200 | p04-002 | Étoile du Centre bleu | Archer | Arme | 30 | Peu commun | +13 DEX, +6 FOR |
| 201 | p04-003 | Aiguilles du Crépuscule | Archer | Arme | 30 | Peu commun | +10 DEX, +6 FOR, +3 CHA |
| 202 | p04-004 | Saïs de bronze | Moine | Arme | 30 | Peu commun | +7 CONC, +12 INT |
| 203 | p04-005 | Bracelets des Crocs courts | Guerrier | Main secondaire | 30 | Peu commun | +2 FOR, +2 DEX, +3 CONST, +78 ARM |
| 204 | p04-006 | Sphères de fer cloutées | Archer | Arme | 30 | Peu commun | +12 DEX, +4 FOR, +3 CHA |
| 205 | p04-007 | Nunchaku de la Chaîne grise | Moine | Arme | 30 | Peu commun | +6 CONC, +13 INT |
| 206 | p04-008 | Lame circulaire du Chasseur | Moine | Arme | 30 | Peu commun | +10 CONC, +9 INT |
| 207 | p04-009 | Bolas des Trois masses | Archer | Arme | 30 | Peu commun | +13 DEX, +6 FOR |
| 208 | p04-010 | Boomerang des Perles rouges | Archer | Arme | 75 | Rare | +32 DEX, +16 FOR, +8 CHA |
| 209 | p04-011 | Fouet du Crochet d’acier | Guerrier | Arme | 30 | Peu commun | +11 FOR, +8 DEX |
| 210 | p04-012 | Gourde rituelle de terre | Moine | Main secondaire | 30 | Peu commun | +3 CONC, +2 INT, +1 CONST, +1 CHA, +28 ARM |
| 211 | p04-013 | Flacon rituel de verre vert | Sorcier | Main secondaire | 30 | Peu commun | +3 INT, +2 CONC, +2 CONST, +13 ARM |
| 212 | p04-014 | Chaîne des Épines d’acier | Archer | Arme | 30 | Peu commun | +10 DEX, +9 FOR |
| 213 | p04-015 | Sarbacane du Roseau rouge | Archer | Arme | 30 | Peu commun | +11 DEX, +8 FOR |
| 214 | p04-016 | Poing des Griffes jumelles | Moine | Arme | 30 | Peu commun | +9 CONC, +7 INT, +3 CHA |
| 215 | p04-017 | Chakrams des Cercles bleus | Archer | Arme | 30 | Peu commun | +11 DEX, +5 FOR, +3 CHA |
| 216 | p04-018 | Étoile des Quatre lames | Archer | Arme | 30 | Peu commun | +12 DEX, +7 FOR |
| 217 | p04-019 | Bâton des Éclisses | Moine | Arme | 30 | Peu commun | +10 CONC, +6 INT, +3 CHA |
| 218 | p04-020 | Gant des Petites griffes | Moine | Arme | 30 | Peu commun | +12 CONC, +7 INT |
| 219 | p04-021 | Brassard de la Lame cachée | Moine | Arme | 30 | Peu commun | +13 CONC, +6 INT |
| 220 | p04-022 | Griffes du Poing d’acier | Moine | Arme | 30 | Peu commun | +6 CONC, +13 INT |
| 221 | p04-023 | Étoile des Vents froids | Archer | Arme | 30 | Peu commun | +11 DEX, +5 FOR, +3 CHA |
| 222 | p04-024 | Éventail des Fleurs peintes | Moine | Main secondaire | 30 | Peu commun | +3 CONC, +1 INT, +3 CONST, +28 ARM |
| 223 | p04-025 | Sabre du Fil rouge | Guerrier | Arme | 30 | Peu commun | +13 FOR, +6 DEX |
| 224 | p04-026 | Hache de la Griffe noire | Guerrier | Arme | 30 | Peu commun | +12 FOR, +7 DEX |
| 225 | p04-027 | Lame des Trois ouvertures | Guerrier | Arme | 30 | Peu commun | +14 FOR, +5 DEX |
| 226 | p04-028 | Hache du Manche vert | Guerrier | Arme | 30 | Peu commun | +15 FOR, +4 DEX |
| 227 | p04-029 | Serpe de bronze | Guerrier | Arme | 30 | Peu commun | +10 FOR, +9 DEX |
| 228 | p04-030 | Faucille des Dents d’ivoire | Guerrier | Arme | 75 | Rare | +34 FOR, +14 DEX, +8 CHA |
| 229 | p04-031 | Ciseaux de combat argentés | Guerrier | Arme | 75 | Rare | +35 FOR, +21 DEX |
| 230 | p04-032 | Boomerang des Liens rouges | Archer | Arme | 30 | Peu commun | +11 DEX, +5 FOR, +3 CHA |
| 231 | p04-033 | Fouet des Épines courbes | Guerrier | Arme | 30 | Peu commun | +10 FOR, +9 DEX |
| 232 | p04-034 | Sabre de la Ligne pourpre | Guerrier | Arme | 30 | Peu commun | +10 FOR, +6 DEX, +3 CHA |
| 233 | p04-035 | Lame des Crocs alignés | Guerrier | Arme | 30 | Peu commun | +12 FOR, +7 DEX |
| 234 | p04-036 | Bâton du Crochet sombre | Moine | Arme | 30 | Peu commun | +6 CONC, +13 INT |
| 235 | p04-037 | Lame de la Vague grise | Guerrier | Arme | 30 | Peu commun | +11 FOR, +8 DEX |
| 236 | p04-038 | Chaîne de l’Étoile verte | Archer | Arme | 30 | Peu commun | +10 DEX, +6 FOR, +3 CHA |
| 237 | p04-039 | Anneau de combat dentelé | Archer | Arme | 30 | Peu commun | +13 DEX, +6 FOR |
| 238 | p04-040 | Étoile du Cœur rubis | Archer | Arme | 75 | Rare | +30 DEX, +18 FOR, +8 CHA |
| 239 | p04-041 | Pointes de chaîne jumelles | Archer | Arme | 30 | Peu commun | +13 DEX, +6 FOR |
| 240 | p04-042 | Fléau des Dards suspendus | Guerrier | Arme | 30 | Peu commun | +15 FOR, +4 DEX |
| 241 | p04-043 | Trident des Pointes bleues | Guerrier | Arme | 30 | Peu commun | +12 FOR, +7 DEX |
| 242 | p04-044 | Faucille du Cordon rouge | Moine | Arme | 30 | Peu commun | +8 CONC, +8 INT, +3 CHA |
| 243 | p04-045 | Cimeterre des Dents noires | Guerrier | Arme | 30 | Peu commun | +13 FOR, +6 DEX |
| 244 | p04-046 | Nunchaku des Masses brunes | Moine | Arme | 125 | Épique | +36 CONC, +73 INT |
| 245 | p04-047 | Serpe de la Lame rouge | Guerrier | Arme | 30 | Peu commun | +13 FOR, +6 DEX |
| 246 | p04-048 | Étoile des Crochets croisés | Archer | Arme | 30 | Peu commun | +11 DEX, +5 FOR, +3 CHA |
| 247 | p04-049 | Crochet de la Griffe claire | Guerrier | Arme | 30 | Peu commun | +10 FOR, +9 DEX |
| 248 | p04-050 | Fourche des Deux pointes | Guerrier | Arme | 30 | Peu commun | +11 FOR, +8 DEX |
| 249 | p05-001 | Massue de l’Os poli | Guerrier | Arme | 30 | Peu commun | +13 FOR, +4 DEX, +2 CHA |
| 250 | p05-002 | Gourdin du Bois tressé | Moine | Arme | 10 | Commun | +2 CONC, +3 INT |
| 251 | p05-003 | Gourdin des Os liés | Guerrier | Arme | 30 | Peu commun | +12 FOR, +7 DEX |
| 252 | p05-004 | Bâton des Ronces fraîches | Moine | Arme | 30 | Peu commun | +9 CONC, +7 INT, +3 CHA |
| 253 | p05-005 | Masse du Fer riveté | Guerrier | Arme | 30 | Peu commun | +12 FOR, +5 DEX, +2 CHA |
| 254 | p05-006 | Fléau de l’Étoile violette | Guerrier | Arme | 30 | Peu commun | +13 FOR, +4 DEX, +2 CHA |
| 255 | p05-007 | Fléau des Deux soleils | Guerrier | Arme | 30 | Peu commun | +14 FOR, +5 DEX |
| 256 | p05-008 | Massue des Crocs rouges | Guerrier | Arme | 30 | Peu commun | +14 FOR, +5 DEX |
| 257 | p05-009 | Gourdin des Pointes blondes | Guerrier | Arme | 30 | Peu commun | +10 FOR, +9 DEX |
| 258 | p05-010 | Masse des Pointes d’ambre | Guerrier | Arme | 30 | Peu commun | +13 FOR, +6 DEX |
| 259 | p05-011 | Massue du Tranchant froid | Guerrier | Arme | 30 | Peu commun | +15 FOR, +4 DEX |
| 260 | p05-012 | Masse des Ailettes claires | Guerrier | Arme | 75 | Rare | +40 FOR, +16 DEX |
| 261 | p05-013 | Masse de la Tige violette | Guerrier | Arme | 30 | Peu commun | +13 FOR, +6 DEX |
| 262 | p05-014 | Masse des Nœuds dorés | Guerrier | Arme | 75 | Rare | +37 FOR, +13 DEX, +6 CHA |
| 263 | p05-015 | Masse du Soleil cramoisi | Guerrier | Arme | 30 | Peu commun | +14 FOR, +5 DEX |
| 264 | p05-016 | Masse du Cristal bleu | Guerrier | Arme | 125 | Épique | +73 FOR, +24 DEX, +12 CHA |
| 265 | p05-017 | Masse de la Pomme étoilée | Guerrier | Arme | 30 | Peu commun | +14 FOR, +5 DEX |
| 266 | p05-018 | Masse de la Fleur de fer | Guerrier | Arme | 30 | Peu commun | +13 FOR, +6 DEX |
| 267 | p05-019 | Masse des Nervures azurées | Guerrier | Arme | 30 | Peu commun | +11 FOR, +8 DEX |
| 268 | p05-020 | Masse de la Cage grise | Guerrier | Arme | 30 | Peu commun | +13 FOR, +6 DEX |
| 269 | p05-021 | Masse des Spirales de cuivre | Guerrier | Arme | 30 | Peu commun | +13 FOR, +6 DEX |
| 270 | p05-022 | Masse des Lames croisées | Guerrier | Arme | 30 | Peu commun | +13 FOR, +4 DEX, +2 CHA |
| 271 | p05-023 | Masse des Plumes d’or | Guerrier | Arme | 75 | Rare | +37 FOR, +19 DEX |
| 272 | p05-024 | Sceptre de la Fleur violette | Sorcier | Arme | 30 | Peu commun | +9 INT, +10 CONC |
| 273 | p05-025 | Masse des Pointes solaires | Guerrier | Arme | 125 | Épique | +72 FOR, +37 DEX |
| 274 | p05-026 | Masse du Fer moussu | Guerrier | Arme | 30 | Peu commun | +14 FOR, +5 DEX |
| 275 | p05-027 | Sceptre de la Spirale pourpre | Sorcier | Arme | 30 | Peu commun | +9 INT, +6 CONC, +4 CHA |
| 276 | p05-028 | Masse des Croix de cuivre | Guerrier | Arme | 30 | Peu commun | +12 FOR, +7 DEX |
| 277 | p05-029 | Masse des Deux couronnes | Guerrier | Arme | 175 | Légendaire | +125 FOR, +41 DEX, +20 CHA |
| 278 | p05-030 | Masse des Disques empilés | Guerrier | Arme | 30 | Peu commun | +11 FOR, +6 DEX, +2 CHA |
| 279 | p05-031 | Marteau du Disque d’argent | Guerrier | Arme | 75 | Rare | +34 FOR, +22 DEX |
| 280 | p05-032 | Marteau du Croissant vert | Guerrier | Arme | 30 | Peu commun | +12 FOR, +7 DEX |
| 281 | p05-033 | Marteau des Griffes de cuivre | Guerrier | Arme | 30 | Peu commun | +14 FOR, +5 DEX |
| 282 | p05-034 | Marteau des Trois pointes d’or | Guerrier | Arme | 75 | Rare | +33 FOR, +23 DEX |
| 283 | p05-035 | Marteau du Cristal brisé | Guerrier | Arme | 125 | Épique | +69 FOR, +40 DEX |
| 284 | p05-036 | Sceptre du Polyèdre violet | Sorcier | Arme | 30 | Peu commun | +10 INT, +6 CONC, +3 CHA |
| 285 | p05-037 | Marteau de la Pierre liée | Guerrier | Arme | 30 | Peu commun | +11 FOR, +8 DEX |
| 286 | p05-038 | Marteau du Bois ferré | Guerrier | Arme | 10 | Commun | +3 FOR, +2 DEX |
| 287 | p05-039 | Marteau du Bloc riveté | Guerrier | Arme | 30 | Peu commun | +13 FOR, +6 DEX |
| 288 | p05-040 | Marteau du Cube de bronze | Guerrier | Arme | 30 | Peu commun | +13 FOR, +4 DEX, +2 CHA |
| 289 | p05-041 | Marteau des Prismes de jade | Guerrier | Arme | 125 | Épique | +80 FOR, +29 DEX |
| 290 | p05-042 | Marteau des Éclats d’ambre | Guerrier | Arme | 125 | Épique | +68 FOR, +41 DEX |
| 291 | p05-043 | Marteau de la Croix émeraude | Guerrier | Arme | 75 | Rare | +43 FOR, +13 DEX |
| 292 | p05-044 | Marteau du Fer noué | Guerrier | Arme | 30 | Peu commun | +14 FOR, +5 DEX |
| 293 | p05-045 | Marteau du Cube azuré | Guerrier | Arme | 30 | Peu commun | +12 FOR, +7 DEX |
| 294 | p05-046 | Marteau des Lames jumelles | Guerrier | Arme | 30 | Peu commun | +14 FOR, +5 DEX |
| 295 | p05-047 | Marteau des Blocs d’acier | Guerrier | Arme | 30 | Peu commun | +11 FOR, +8 DEX |
| 296 | p05-048 | Marteau du Nœud turquoise | Guerrier | Arme | 30 | Peu commun | +13 FOR, +4 DEX, +2 CHA |
| 297 | p05-049 | Marteau de la Hache solaire | Guerrier | Arme | 125 | Épique | +69 FOR, +28 DEX, +12 CHA |
| 298 | p05-050 | Marteau du Fer incandescent | Guerrier | Arme | 30 | Peu commun | +14 FOR, +5 DEX |
| 299 | p06-001 | Grimoire du Sceau fendu | Sorcier | Main secondaire | 30 | Peu commun | +2 INT, +3 CONC, +2 CONST, +14 ARM |
| 300 | p06-002 | Grimoire du Triangle violet | Moine | Main secondaire | 30 | Peu commun | +3 CONC, +2 INT, +2 CONST, +28 ARM |
| 301 | p06-003 | Grimoire de la Mousse verte | Sorcier | Main secondaire | 30 | Peu commun | +2 INT, +3 CONC, +2 CONST, +14 ARM |
| 302 | p06-004 | Grimoire du Cuir cerclé | Sorcier | Main secondaire | 10 | Commun | +1 INT, +1 CONC, +13 ARM |
| 303 | p06-005 | Grimoire du Cristal pourpre | Sorcier | Main secondaire | 125 | Épique | +24 INT, +9 CONC, +11 CONST, +15 ARM |
| 304 | p06-006 | Grimoire de l’Écorce vivante | Moine | Main secondaire | 30 | Peu commun | +2 CONC, +3 INT, +2 CONST, +28 ARM |
| 305 | p06-007 | Grimoire des Coutures d’or | Moine | Main secondaire | 75 | Rare | +11 CONC, +4 INT, +7 CONST, +29 ARM |
| 306 | p06-008 | Grimoire des Nuages bleus | Moine | Main secondaire | 30 | Peu commun | +4 CONC, +1 INT, +2 CONST, +28 ARM |
| 307 | p06-009 | Grimoire du Fil écarlate | Sorcier | Main secondaire | 30 | Peu commun | +2 INT, +3 CONC, +2 CONST, +14 ARM |
| 308 | p06-010 | Grimoire de l’Étoile cerclée | Sorcier | Main secondaire | 30 | Peu commun | +2 INT, +2 CONC, +3 CONST, +14 ARM |
| 309 | p06-011 | Grimoire des Braises couchées | Sorcier | Main secondaire | 30 | Peu commun | +2 INT, +2 CONC, +2 CONST, +1 CHA, +14 ARM |
| 310 | p06-012 | Livre de la Fleur dorée | Moine | Main secondaire | 75 | Rare | +7 CONC, +6 INT, +9 CONST, +29 ARM |
| 311 | p06-013 | Carnet de la Boucle de cuir | Sorcier | Main secondaire | 10 | Commun | +1 INT, +1 CONC, +13 ARM |
| 312 | p06-014 | Grimoire du Tourbillon d’eau | Sorcier | Main secondaire | 30 | Peu commun | +2 INT, +3 CONC, +2 CONST, +14 ARM |
| 313 | p06-015 | Grimoire du Vortex violet | Moine | Main secondaire | 30 | Peu commun | +2 CONC, +2 INT, +3 CONST, +28 ARM |
| 314 | p06-016 | Livre de la Lumière dorée | Moine | Main secondaire | 75 | Rare | +8 CONC, +5 INT, +9 CONST, +29 ARM |
| 315 | p06-017 | Grimoire de l’Étoile glacée | Moine | Main secondaire | 30 | Peu commun | +3 CONC, +2 INT, +1 CONST, +1 CHA, +28 ARM |
| 316 | p06-018 | Grimoire de la Flamme ouverte | Sorcier | Main secondaire | 125 | Épique | +13 INT, +19 CONC, +12 CONST, +15 ARM |
| 317 | p06-019 | Traité de la Lame droite | Guerrier | Main secondaire | 30 | Peu commun | +2 FOR, +1 DEX, +4 CONST, +78 ARM |
| 318 | p06-020 | Livre de la Bannière pourpre | Guerrier | Main secondaire | 30 | Peu commun | +2 FOR, +2 DEX, +2 CONST, +1 CHA, +78 ARM |
| 319 | p06-021 | Grimoire de la Goutte bleue | Moine | Main secondaire | 30 | Peu commun | +3 CONC, +2 INT, +2 CONST, +28 ARM |
| 320 | p06-022 | Livre du Soleil rayonnant | Sorcier | Main secondaire | 30 | Peu commun | +2 INT, +3 CONC, +2 CONST, +13 ARM |
| 321 | p06-023 | Traité de l’Arc forestier | Archer | Main secondaire | 30 | Peu commun | +2 DEX, +2 FOR, +3 CONST, +23 ARM |
| 322 | p06-024 | Traité de la Hache grise | Guerrier | Main secondaire | 30 | Peu commun | +2 FOR, +2 DEX, +2 CONST, +1 CHA, +78 ARM |
| 323 | p06-025 | Grimoire de la Baguette d’or | Moine | Main secondaire | 75 | Rare | +9 CONC, +4 INT, +9 CONST, +29 ARM |
| 324 | p06-026 | Traité du Marteau de cuivre | Guerrier | Main secondaire | 30 | Peu commun | +3 FOR, +1 DEX, +2 CONST, +1 CHA, +78 ARM |
| 325 | p06-027 | Grimoire des Trois flammes | Sorcier | Main secondaire | 125 | Épique | +16 INT, +10 CONC, +9 CONST, +9 CHA, +15 ARM |
| 326 | p06-028 | Livre des Vents clairs | Sorcier | Main secondaire | 30 | Peu commun | +3 INT, +2 CONC, +1 CONST, +1 CHA, +13 ARM |
| 327 | p06-029 | Grimoire de l’Éclair jaune | Moine | Main secondaire | 30 | Peu commun | +3 CONC, +2 INT, +2 CONST, +28 ARM |
| 328 | p06-030 | Livre des Feuilles jumelles | Moine | Main secondaire | 30 | Peu commun | +3 CONC, +2 INT, +2 CONST, +28 ARM |
| 329 | p06-031 | Grimoire de l’Œil rouge | Sorcier | Main secondaire | 30 | Peu commun | +3 INT, +2 CONC, +1 CONST, +1 CHA, +14 ARM |
| 330 | p06-032 | Grimoire de la Lune violette | Sorcier | Main secondaire | 125 | Épique | +17 INT, +9 CONC, +9 CONST, +9 CHA, +15 ARM |
| 331 | p06-033 | Livre des Pages ivoire | Moine | Main secondaire | 75 | Rare | +7 CONC, +6 INT, +5 CONST, +4 CHA, +29 ARM |
| 332 | p06-034 | Livre des Notes végétales | Sorcier | Main secondaire | 30 | Peu commun | +3 INT, +1 CONC, +3 CONST, +13 ARM |
| 333 | p06-035 | Registre du Parchemin déroulé | Sorcier | Main secondaire | 30 | Peu commun | +2 INT, +2 CONC, +3 CONST, +13 ARM |
| 334 | p06-036 | Livre des Pages solaires | Sorcier | Main secondaire | 125 | Épique | +17 INT, +10 CONC, +17 CONST, +14 ARM |
| 335 | p06-037 | Grimoire du Signe noir | Moine | Main secondaire | 30 | Peu commun | +2 CONC, +2 INT, +2 CONST, +1 CHA, +28 ARM |
| 336 | p06-038 | Grimoire de la Tache sombre | Sorcier | Main secondaire | 30 | Peu commun | +2 INT, +3 CONC, +2 CONST, +14 ARM |
| 337 | p06-039 | Grimoire des Griffures profondes | Sorcier | Main secondaire | 30 | Peu commun | +3 INT, +2 CONC, +1 CONST, +1 CHA, +14 ARM |
| 338 | p06-040 | Livre du Lien d’argent | Moine | Main secondaire | 75 | Rare | +4 CONC, +12 INT, +6 CONST, +29 ARM |
| 339 | p06-041 | Grimoire de la Porte close | Sorcier | Main secondaire | 30 | Peu commun | +2 INT, +2 CONC, +2 CONST, +1 CHA, +14 ARM |
| 340 | p06-042 | Livre du Camée d’or | Sorcier | Main secondaire | 75 | Rare | +7 INT, +9 CONC, +6 CONST, +13 ARM |
| 341 | p06-043 | Grimoire des Runes levées | Sorcier | Main secondaire | 125 | Épique | +15 INT, +11 CONC, +9 CONST, +9 CHA, +15 ARM |
| 342 | p06-044 | Grimoire de la Fiole bleue | Moine | Main secondaire | 30 | Peu commun | +3 CONC, +2 INT, +2 CONST, +28 ARM |
| 343 | p06-045 | Traité des Rouages dorés | Sorcier | Main secondaire | 75 | Rare | +7 INT, +9 CONC, +6 CONST, +13 ARM |
| 344 | p06-046 | Carnet du Cuir gravé | Moine | Main secondaire | 10 | Commun | +1 CONC, +1 CONST, +22 ARM |
| 345 | p06-047 | Grimoire de l’Écriture effacée | Sorcier | Main secondaire | 30 | Peu commun | +2 INT, +3 CONC, +2 CONST, +14 ARM |
| 346 | p06-048 | Grimoire du Crâne cornu | Moine | Main secondaire | 30 | Peu commun | +1 CONC, +4 INT, +2 CONST, +28 ARM |
| 347 | p06-049 | Grimoire de la Gueule de cuivre | Sorcier | Main secondaire | 30 | Peu commun | +2 INT, +3 CONC, +2 CONST, +14 ARM |
| 348 | p06-050 | Grimoire de la Pierre verte | Sorcier | Main secondaire | 30 | Peu commun | +3 INT, +1 CONC, +3 CONST, +14 ARM |
| 349 | p08-001 | Tunique des Liens de toile | Moine | Corps | 5 | Commun | +1 CONC, +1 CONST, +54 ARM |
| 350 | p08-002 | Veste du Cuir cousu | Archer | Corps | 10 | Commun | +1 DEX, +1 FOR, +1 CONST, +1 CHA, +54 ARM |
| 351 | p08-004 | Pourpoint des Lacets rouges | Archer | Corps | 20 | Commun | +3 DEX, +2 FOR, +3 CONST, +54 ARM |
| 352 | p08-005 | Cuirasse du Cerf turquoise | Guerrier | Corps | 50 | Rare | +8 FOR, +6 DEX, +16 CONST, +194 ARM |
| 353 | p08-006 | Cuirasse des Rivets écarlates | Guerrier | Corps | 50 | Rare | +7 FOR, +7 DEX, +16 CONST, +194 ARM |
| 354 | p08-007 | Tunique du Drap rouge | Archer | Corps | 20 | Commun | +2 DEX, +2 FOR, +2 CONST, +2 CHA, +54 ARM |
| 355 | p08-008 | Cape de la Feuille verte | Archer | Corps | 10 | Commun | +1 DEX, +1 FOR, +2 CONST, +54 ARM |
| 356 | p08-010 | Veste des Écailles de cuivre | Archer | Corps | 20 | Commun | +3 DEX, +2 FOR, +3 CONST, +54 ARM |
| 357 | p08-011 | Tunique de l’Épaulière claire | Moine | Corps | 10 | Commun | +1 CONC, +2 INT, +1 CONST, +54 ARM |
| 358 | p08-012 | Veste des Brides brunes | Archer | Corps | 20 | Commun | +3 DEX, +2 FOR, +3 CONST, +67 ARM |
| 359 | p08-013 | Veste des Fourrures rousses | Archer | Corps | 30 | Peu commun | +5 DEX, +6 FOR, +4 CONST, +55 ARM |
| 360 | p08-014 | Cuirasse des Nervures sylvestres | Guerrier | Corps | 100 | Rare | +32 FOR, +13 DEX, +15 CONST, +197 ARM |
| 361 | p08-015 | Veste des Épaules rivetées | Archer | Corps | 30 | Peu commun | +5 DEX, +4 FOR, +3 CONST, +3 CHA, +55 ARM |
| 362 | p08-016 | Pourpoint du Col sombre | Archer | Corps | 50 | Rare | +9 DEX, +9 FOR, +6 CONST, +6 CHA, +57 ARM |
| 363 | p08-017 | Cuirasse des Gravures bleues | Guerrier | Corps | 75 | Rare | +17 FOR, +12 DEX, +16 CONST, +196 ARM |
| 364 | p08-018 | Veste de l’Épaulière ocre | Archer | Corps | 30 | Peu commun | +6 DEX, +3 FOR, +3 CONST, +3 CHA, +55 ARM |
| 365 | p08-019 | Haubert du Col fourré | Guerrier | Corps | 50 | Rare | +9 FOR, +7 DEX, +8 CONST, +6 CHA, +194 ARM |
| 366 | p08-020 | Pourpoint du Bord cramoisi | Moine | Corps | 10 | Commun | +1 CONC, +1 INT, +1 CONST, +1 CHA, +54 ARM |
| 367 | p08-021 | Cuirasse des Volutes d’argent | Guerrier | Corps | 75 | Rare | +12 FOR, +9 DEX, +24 CONST, +196 ARM |
| 368 | p08-022 | Armure du Fantassin azuré | Guerrier | Corps | 100 | Rare | +31 FOR, +14 DEX, +15 CONST, +197 ARM |
| 369 | p08-023 | Cuirasse des Épines d’acier | Guerrier | Corps | 100 | Rare | +22 FOR, +17 DEX, +21 CONST, +197 ARM |
| 370 | p08-024 | Cuirasse des Bordures de bronze | Guerrier | Corps | 75 | Rare | +26 FOR, +8 DEX, +11 CONST, +196 ARM |
| 371 | p08-025 | Veste des Plaques vertes | Archer | Corps | 50 | Rare | +11 DEX, +11 FOR, +8 CONST, +57 ARM |
| 372 | p08-026 | Cuirasse du Fer émeraude | Guerrier | Corps | 125 | Épique | +34 FOR, +23 DEX, +30 CONST, +201 ARM |
| 373 | p08-027 | Haubert du Soleil jaune | Guerrier | Corps | 125 | Épique | +35 FOR, +22 DEX, +30 CONST, +201 ARM |
| 374 | p08-028 | Haubert des Écailles bleues | Guerrier | Corps | 100 | Rare | +17 FOR, +16 DEX, +15 CONST, +12 CHA, +197 ARM |
| 375 | p08-029 | Cuirasse des Plaques mauves | Guerrier | Corps | 125 | Épique | +25 FOR, +16 DEX, +46 CONST, +201 ARM |
| 376 | p08-030 | Cuirasse des Arêtes d’or | Guerrier | Corps | 150 | Épique | +36 FOR, +32 DEX, +37 CONST, +202 ARM |
| 377 | p08-031 | Cuirasse du Regard argenté | Guerrier | Corps | 150 | Épique | +38 FOR, +30 DEX, +37 CONST, +202 ARM |
| 378 | p08-032 | Veste du Mantelet violet | Archer | Corps | 75 | Rare | +22 DEX, +12 FOR, +11 CONST, +58 ARM |
| 379 | p08-033 | Cuirasse du Soleil brûlant | Guerrier | Corps | 175 | Légendaire | +43 FOR, +27 DEX, +79 CONST, +206 ARM |
| 380 | p08-034 | Armure des Écailles sylvestres | Guerrier | Corps | 125 | Épique | +44 FOR, +21 DEX, +22 CONST, +201 ARM |
| 381 | p08-035 | Cuirasse des Pointes violettes | Guerrier | Corps | 150 | Épique | +28 FOR, +21 DEX, +56 CONST, +202 ARM |
| 382 | p08-036 | Haubert des Ailes de fer | Guerrier | Corps | 150 | Épique | +60 FOR, +19 DEX, +26 CONST, +202 ARM |
| 383 | p08-038 | Robe des Perles pourpres | Sorcier | Corps | 75 | Rare | +17 INT, +10 CONC, +9 CONST, +9 CHA, +32 ARM |
| 384 | p08-040 | Robe des Runes pâles | Moine | Corps | 20 | Commun | +2 CONC, +2 INT, +2 CONST, +2 CHA, +67 ARM |
| 385 | p08-041 | Robe des Coutures d’argent | Sorcier | Corps | 50 | Rare | +10 INT, +12 CONC, +8 CONST, +32 ARM |
| 386 | p08-042 | Robe des Arabesques rouges | Sorcier | Corps | 75 | Rare | +15 INT, +12 CONC, +9 CONST, +9 CHA, +32 ARM |
| 387 | p08-043 | Robe de la Nuit azurée | Sorcier | Corps | 100 | Rare | +31 INT, +14 CONC, +15 CONST, +32 ARM |
| 388 | p08-044 | Manteau de la Broche solaire | Sorcier | Corps | 100 | Rare | +33 INT, +12 CONC, +15 CONST, +32 ARM |
| 389 | p08-045 | Tunique de la Mousse douce | Moine | Corps | 75 | Rare | +9 CONC, +24 INT, +12 CONST, +71 ARM |
| 390 | p08-046 | Robe des Galons violets | Sorcier | Corps | 125 | Épique | +45 INT, +20 CONC, +22 CONST, +33 ARM |
| 391 | p08-047 | Robe des Perles de lumière | Moine | Corps | 150 | Épique | +22 CONC, +56 INT, +27 CONST, +75 ARM |
| 392 | p08-048 | Manteau de la Terre rouge | Moine | Corps | 75 | Rare | +23 CONC, +9 INT, +13 CONST, +71 ARM |
| 393 | p08-049 | Pourpoint du Fil améthyste | Sorcier | Corps | 50 | Rare | +17 INT, +6 CONC, +7 CONST, +32 ARM |
| 394 | p08-050 | Tunique des Liens bleus | Sorcier | Corps | 30 | Peu commun | +8 INT, +3 CONC, +4 CONST, +31 ARM |
| 395 | p09-001 | Capuche du Guetteur ocre | Archer | Tête | 10 | Commun | +1 DEX, +1 CONST, +19 ARM |
| 396 | p09-002 | Veste du Guetteur ocre | Archer | Corps | 10 | Commun | +1 DEX, +2 FOR, +1 CONST, +54 ARM |
| 397 | p09-003 | Gants du Guetteur ocre | Archer | Main secondaire | 10 | Commun | +1 DEX, +1 CONST, +22 ARM |
| 398 | p09-004 | Pantalon du Guetteur ocre | Archer | Jambes | 10 | Commun | +1 DEX, +1 FOR, +1 CONST, +26 ARM |
| 399 | p09-005 | Bottes du Guetteur ocre | Archer | Pieds | 10 | Commun | +1 DEX, +1 CONST, +17 ARM |
| 400 | p09-006 | Capuche de la Ronde noire | Archer | Tête | 50 | Rare | +5 DEX, +6 FOR, +4 CONST, +20 ARM |
| 401 | p09-007 | Veste de la Ronde noire | Archer | Corps | 50 | Rare | +10 DEX, +8 FOR, +6 CONST, +6 CHA, +57 ARM |
| 402 | p09-008 | Gants de la Ronde noire | Archer | Main secondaire | 50 | Rare | +5 DEX, +6 FOR, +4 CONST, +23 ARM |
| 403 | p09-009 | Pantalon de la Ronde noire | Archer | Jambes | 50 | Rare | +8 DEX, +8 FOR, +6 CONST, +28 ARM |
| 404 | p09-010 | Bottes de la Ronde noire | Archer | Pieds | 50 | Rare | +5 DEX, +4 FOR, +3 CONST, +3 CHA, +18 ARM |
| 405 | p10-001 | Casque de la Garde de cuivre | Guerrier | Tête | 20 | Commun | +1 FOR, +1 DEX, +2 CONST, +68 ARM |
| 406 | p10-002 | Casque du Veilleur à lunettes | Guerrier | Tête | 75 | Rare | +7 FOR, +4 DEX, +12 CONST, +70 ARM |
| 407 | p10-003 | Cuirasse de la Garde de cuivre | Guerrier | Corps | 20 | Commun | +4 FOR, +2 DEX, +2 CONST, +188 ARM |
| 408 | p10-004 | Cuirasse du Veilleur à lunettes | Guerrier | Corps | 75 | Rare | +13 FOR, +8 DEX, +24 CONST, +196 ARM |
| 409 | p10-005 | Gants de la Garde de cuivre | Guerrier | Main secondaire | 20 | Commun | +1 FOR, +1 DEX, +1 CONST, +1 CHA, +77 ARM |
| 410 | p10-006 | Gants du Veilleur à lunettes | Guerrier | Main secondaire | 75 | Rare | +8 FOR, +4 DEX, +6 CONST, +4 CHA, +80 ARM |
| 411 | p10-007 | Tassettes de la Garde de cuivre | Guerrier | Jambes | 20 | Commun | +2 FOR, +1 DEX, +3 CONST, +92 ARM |
| 412 | p10-008 | Tassettes du Veilleur à lunettes | Guerrier | Jambes | 75 | Rare | +18 FOR, +7 DEX, +9 CONST, +95 ARM |
| 413 | p10-009 | Bottes de la Garde de cuivre | Guerrier | Pieds | 20 | Commun | +2 FOR, +1 DEX, +1 CONST, +58 ARM |
| 414 | p10-010 | Bottes du Veilleur à lunettes | Guerrier | Pieds | 75 | Rare | +6 FOR, +5 DEX, +12 CONST, +60 ARM |
| 415 | p11-001 | Bottes du Marcheur brun | Archer | Pieds | 10 | Commun | +1 FOR, +1 CONST, +17 ARM |
| 416 | p11-002 | Bottes des Deux brides | Archer | Pieds | 30 | Peu commun | +3 DEX, +2 FOR, +2 CONST, +1 CHA, +17 ARM |
| 417 | p11-004 | Bottes des Plaques claires | Guerrier | Pieds | 30 | Peu commun | +3 FOR, +2 DEX, +3 CONST, +59 ARM |
| 418 | p11-005 | Bottes des Plaques d’or | Guerrier | Pieds | 75 | Rare | +7 FOR, +4 DEX, +12 CONST, +60 ARM |
| 419 | p11-006 | Bottes des Crocs de braise | Guerrier | Pieds | 30 | Peu commun | +5 FOR, +1 DEX, +2 CONST, +59 ARM |
| 420 | p11-007 | Bottes des Crocs turquoise | Archer | Pieds | 30 | Peu commun | +4 DEX, +2 FOR, +2 CONST, +17 ARM |
| 421 | p11-008 | Bottes du Cristal de nuit | Sorcier | Pieds | 125 | Épique | +12 INT, +20 CONC, +12 CONST, +10 ARM |
| 422 | p11-011 | Bottes des Coutures vertes | Archer | Pieds | 30 | Peu commun | +2 DEX, +2 FOR, +2 CONST, +2 CHA, +17 ARM |
| 423 | p11-013 | Solerets du Soleil rouge | Guerrier | Pieds | 30 | Peu commun | +3 FOR, +1 DEX, +4 CONST, +59 ARM |
| 424 | p11-014 | Solerets de la Nuit pourpre | Guerrier | Pieds | 30 | Peu commun | +2 FOR, +2 DEX, +4 CONST, +59 ARM |
| 425 | p11-015 | Bottes des Arêtes d’argent | Guerrier | Pieds | 75 | Rare | +7 FOR, +6 DEX, +6 CONST, +4 CHA, +60 ARM |
| 426 | p11-016 | Gant de la Paume brune | Archer | Main secondaire | 125 | Épique | +23 DEX, +10 FOR, +11 CONST, +30 ARM |
| 427 | p11-017 | Brassard du Fer martelé | Guerrier | Main secondaire | 30 | Peu commun | +3 FOR, +2 DEX, +2 CONST, +78 ARM |
| 428 | p11-018 | Gantelet des Écailles grises | Guerrier | Main secondaire | 30 | Peu commun | +4 FOR, +1 DEX, +2 CONST, +78 ARM |
| 429 | p11-019 | Brassard des Reflets de cuivre | Guerrier | Main secondaire | 30 | Peu commun | +3 FOR, +2 DEX, +2 CONST, +78 ARM |
| 430 | p11-020 | Gantelet des Nuages bleus | Sorcier | Main secondaire | 30 | Peu commun | +2 INT, +2 CONC, +3 CONST, +13 ARM |
| 431 | p11-021 | Brassard du Cristal azuré | Sorcier | Main secondaire | 125 | Épique | +13 INT, +13 CONC, +9 CONST, +9 CHA, +14 ARM |
| 432 | p11-022 | Brassard de la Flamme rouge | Sorcier | Main secondaire | 125 | Épique | +14 INT, +12 CONC, +18 CONST, +14 ARM |
| 433 | p11-023 | Brassard des Plaques vertes | Guerrier | Main secondaire | 30 | Peu commun | +2 FOR, +1 DEX, +4 CONST, +78 ARM |
| 434 | p11-024 | Manchette du Fil cramoisi | Moine | Main secondaire | 30 | Peu commun | +2 CONC, +2 INT, +3 CONST, +28 ARM |
| 435 | p11-025 | Manchette du Fil sylvestre | Archer | Main secondaire | 30 | Peu commun | +3 DEX, +1 FOR, +3 CONST, +23 ARM |
| 436 | p11-026 | Gant du Poignet bleu | Sorcier | Main secondaire | 30 | Peu commun | +3 INT, +2 CONC, +2 CONST, +13 ARM |
| 437 | p11-027 | Gant du Poignet écarlate | Sorcier | Main secondaire | 30 | Peu commun | +3 INT, +1 CONC, +3 CONST, +13 ARM |
| 438 | p11-028 | Brassard de l’Aile dorée | Guerrier | Main secondaire | 75 | Rare | +6 FOR, +4 DEX, +12 CONST, +80 ARM |
| 439 | p11-029 | Manchette des Galons de braise | Moine | Main secondaire | 30 | Peu commun | +2 CONC, +2 INT, +3 CONST, +28 ARM |
| 440 | p11-030 | Gilet du Cuir terreux | Archer | Corps | 10 | Commun | +2 DEX, +1 FOR, +1 CONST, +54 ARM |
| 441 | p11-031 | Plastron du Blason vert | Guerrier | Corps | 30 | Peu commun | +4 FOR, +3 DEX, +8 CONST, +191 ARM |
| 442 | p11-032 | Plastron des Plaques bleues | Guerrier | Corps | 30 | Peu commun | +5 FOR, +2 DEX, +8 CONST, +191 ARM |
| 443 | p11-033 | Cuirasse du Fer martelé | Guerrier | Corps | 10 | Commun | +1 FOR, +1 DEX, +2 CONST, +148 ARM |
| 444 | p11-034 | Cuirasse de l’Épaule d’or | Guerrier | Corps | 75 | Rare | +11 FOR, +10 DEX, +24 CONST, +196 ARM |
| 445 | p11-035 | Cuirasse de l’Épaule écarlate | Guerrier | Corps | 10 | Commun | +2 FOR, +1 DEX, +1 CONST, +148 ARM |
| 446 | p11-036 | Tunique de l’Étoffe azurée | Sorcier | Corps | 30 | Peu commun | +6 INT, +3 CONC, +6 CONST, +31 ARM |
| 447 | p11-037 | Robe des Boutons violets | Sorcier | Corps | 30 | Peu commun | +5 INT, +4 CONC, +6 CONST, +31 ARM |
| 448 | p11-038 | Robe du Col safran | Moine | Corps | 30 | Peu commun | +5 CONC, +4 INT, +6 CONST, +69 ARM |
| 449 | p11-039 | Cuirasse des Lignes de givre | Guerrier | Corps | 125 | Épique | +49 FOR, +16 DEX, +22 CONST, +201 ARM |
| 450 | p11-040 | Cuirasse des Lignes de braise | Guerrier | Corps | 10 | Commun | +1 FOR, +1 DEX, +2 CONST, +148 ARM |
| 451 | p11-041 | Manteau de la Nuit violette | Sorcier | Corps | 30 | Peu commun | +5 INT, +6 CONC, +4 CONST, +31 ARM |
| 452 | p11-042 | Cape du Bord d’argent | Sorcier | Corps | 75 | Rare | +15 INT, +17 CONC, +13 CONST, +32 ARM |
| 453 | p11-043 | Veste des Bandes croisées | Archer | Corps | 30 | Peu commun | +8 DEX, +3 FOR, +4 CONST, +55 ARM |
| 454 | p11-044 | Haubert des Écailles claires | Guerrier | Corps | 30 | Peu commun | +8 FOR, +3 DEX, +4 CONST, +191 ARM |
| 455 | p11-045 | Cuirasse de la Garde bleue | Guerrier | Corps | 10 | Commun | +1 FOR, +1 DEX, +2 CONST, +148 ARM |
| 456 | p11-046 | Cuirasse du Bloc solaire | Guerrier | Corps | 125 | Épique | +26 FOR, +15 DEX, +46 CONST, +201 ARM |
| 457 | p11-047 | Veste des Brides émeraude | Archer | Corps | 75 | Rare | +25 DEX, +9 FOR, +11 CONST, +58 ARM |
| 458 | p11-048 | Heaume des Ailes d’or | Guerrier | Tête | 75 | Rare | +11 FOR, +6 DEX, +6 CONST, +70 ARM |
| 459 | p11-049 | Heaume des Ailes écarlates | Guerrier | Tête | 75 | Rare | +8 FOR, +3 DEX, +12 CONST, +70 ARM |
| 460 | p11-050 | Heaume de l’Étoile bleue | Guerrier | Tête | 30 | Peu commun | +3 FOR, +1 DEX, +4 CONST, +68 ARM |
| 461 | p11-051 | Heaume des Pointes violettes | Guerrier | Tête | 30 | Peu commun | +3 FOR, +2 DEX, +3 CONST, +68 ARM |
| 462 | p11-052 | Casque du Fer rouge | Guerrier | Tête | 30 | Peu commun | +4 FOR, +2 DEX, +2 CONST, +68 ARM |
| 463 | p11-053 | Heaume de la Crête turquoise | Guerrier | Tête | 30 | Peu commun | +2 FOR, +2 DEX, +4 CONST, +68 ARM |
| 464 | p11-054 | Casque des Plaques de bronze | Archer | Tête | 30 | Peu commun | +3 DEX, +2 FOR, +3 CONST, +20 ARM |
| 465 | p11-055 | Heaume de la Plume violette | Guerrier | Tête | 75 | Rare | +9 FOR, +6 DEX, +8 CONST, +70 ARM |
| 466 | p11-056 | Heaume de la Plume rouge | Guerrier | Tête | 75 | Rare | +10 FOR, +5 DEX, +8 CONST, +70 ARM |
| 467 | p11-057 | Heaume des Cornes claires | Guerrier | Tête | 30 | Peu commun | +2 FOR, +3 DEX, +3 CONST, +68 ARM |
| 468 | p11-058 | Capuche du Ruban vert | Archer | Tête | 30 | Peu commun | +3 DEX, +2 FOR, +3 CONST, +20 ARM |
| 469 | p11-059 | Capuche du Ruban bleu | Sorcier | Tête | 30 | Peu commun | +4 INT, +2 CONC, +2 CONST, +11 ARM |
| 470 | p11-060 | Casque de la Crinière azurée | Guerrier | Tête | 30 | Peu commun | +2 FOR, +2 DEX, +4 CONST, +68 ARM |
| 471 | p11-061 | Chapeau du Rubis vert | Sorcier | Tête | 75 | Rare | +8 INT, +6 CONC, +9 CONST, +11 ARM |
| 472 | p11-062 | Chapeau du Rubis rose | Sorcier | Tête | 75 | Rare | +8 INT, +5 CONC, +5 CONST, +5 CHA, +11 ARM |
| 473 | p11-063 | Épée de l’Acier étoilé | Guerrier | Arme | 30 | Peu commun | +9 FOR, +10 DEX |
| 474 | p11-064 | Épée du Bronze simple | Guerrier | Arme | 30 | Peu commun | +13 FOR, +6 DEX |
| 475 | p11-065 | Épée du Fil argenté | Guerrier | Arme | 75 | Rare | +38 FOR, +18 DEX |
| 476 | p11-066 | Épée de l’Émeraude enchâssée | Guerrier | Arme | 75 | Rare | +32 FOR, +24 DEX |
| 477 | p11-067 | Épée de la Garde sobre | Guerrier | Arme | 30 | Peu commun | +12 FOR, +7 DEX |
| 478 | p11-068 | Épée des Traits azurés | Guerrier | Arme | 30 | Peu commun | +11 FOR, +8 DEX |
| 479 | p11-069 | Épée des Bords cramoisis | Guerrier | Arme | 30 | Peu commun | +11 FOR, +8 DEX |
| 480 | p11-070 | Épée du Croissant violet | Guerrier | Arme | 30 | Peu commun | +11 FOR, +8 DEX |
| 481 | p11-071 | Épée des Entailles d’or | Guerrier | Arme | 75 | Rare | +30 FOR, +26 DEX |
| 482 | p11-072 | Épée du Masque doré | Guerrier | Arme | 75 | Rare | +31 FOR, +25 DEX |
| 483 | p11-073 | Dague de la Pointe bleue | Archer | Arme | 30 | Peu commun | +12 DEX, +7 FOR |
| 484 | p11-074 | Dague du Bronze clair | Archer | Arme | 30 | Peu commun | +10 DEX, +5 FOR, +4 CHA |
| 485 | p11-075 | Dague du Fer clair | Archer | Arme | 30 | Peu commun | +10 DEX, +9 FOR |
| 486 | p11-076 | Dague de la Lame azurée | Archer | Arme | 30 | Peu commun | +10 DEX, +9 FOR |
| 487 | p11-077 | Dague de la Corne verte | Archer | Arme | 30 | Peu commun | +10 DEX, +9 FOR |
| 488 | p11-078 | Dague des Éclats roses | Archer | Arme | 125 | Épique | +64 DEX, +45 FOR |
| 489 | p11-079 | Bâton de la Vrille de bois | Moine | Arme | 10 | Commun | +2 CONC, +3 INT |
| 490 | p11-080 | Bâton de la Feuille carrée | Sorcier | Arme | 30 | Peu commun | +10 INT, +9 CONC |
| 491 | p11-081 | Bâton de l’Orbe tournoyant | Sorcier | Arme | 30 | Peu commun | +11 INT, +8 CONC |
| 492 | p11-082 | Bâton du Soleil cerclé | Sorcier | Arme | 30 | Peu commun | +9 INT, +10 CONC |
| 493 | p11-083 | Bâton des Perles écarlates | Moine | Arme | 75 | Rare | +36 CONC, +20 INT |
| 494 | p11-084 | Bâton du Crâne des landes | Sorcier | Arme | 30 | Peu commun | +10 INT, +5 CONC, +4 CHA |
| 495 | p11-085 | Bâton de l’Émeraude fourchue | Sorcier | Arme | 75 | Rare | +30 INT, +15 CONC, +11 CHA |
| 496 | p11-086 | Arc des Branches de jade | Archer | Arme | 75 | Rare | +34 DEX, +15 FOR, +7 CHA |
| 497 | p11-087 | Arc de la Corne glacée | Archer | Arme | 30 | Peu commun | +15 DEX, +4 FOR |
| 498 | p11-088 | Arc des Courbes solaires | Archer | Arme | 125 | Épique | +86 DEX, +23 FOR |
| 499 | p11-089 | Arc du Bois orangé | Archer | Arme | 10 | Commun | +4 DEX, +1 FOR |
| 500 | p11-090 | Anneau de l’Orbe rouge | Sorcier | Main secondaire | 30 | Peu commun | +2 INT, +2 CONC, +2 CONST, +1 CHA, +13 ARM |
| 501 | p11-091 | Anneau du Sillon solaire | Sorcier | Main secondaire | 125 | Épique | +22 INT, +11 CONC, +11 CONST, +14 ARM |
| 502 | p11-092 | Anneau du Regard violet | Archer | Main secondaire | 30 | Peu commun | +2 DEX, +2 FOR, +2 CONST, +1 CHA, +23 ARM |
| 503 | p11-093 | Anneau de l’Éclat bleu | Guerrier | Main secondaire | 125 | Épique | +16 FOR, +13 DEX, +15 CONST, +82 ARM |
| 504 | p11-094 | Anneau de l’Orbe vert | Sorcier | Main secondaire | 30 | Peu commun | +2 INT, +2 CONC, +2 CONST, +1 CHA, +13 ARM |
| 505 | p11-095 | Anneau de bronze simple | Archer | Main secondaire | 30 | Peu commun | +2 DEX, +2 FOR, +2 CONST, +1 CHA, +23 ARM |
| 506 | p11-097 | Anneau du Cœur cramoisi | Moine | Main secondaire | 30 | Peu commun | +3 CONC, +2 INT, +2 CONST, +28 ARM |
| 507 | p11-098 | Anneau de la Pierre améthyste | Guerrier | Main secondaire | 75 | Rare | +7 FOR, +7 DEX, +8 CONST, +80 ARM |
| 508 | p11-099 | Anneau du Cube pourpre | Sorcier | Main secondaire | 30 | Peu commun | +2 INT, +3 CONC, +2 CONST, +13 ARM |
| 509 | p11-100 | Anneau du Cube rubis | Archer | Main secondaire | 75 | Rare | +9 DEX, +5 FOR, +4 CONST, +4 CHA, +23 ARM |
| 510 | p11-101 | Anneau du Saphir incliné | Sorcier | Main secondaire | 10 | Commun | +1 INT, +1 CONC, +13 ARM |
| 511 | p11-102 | Anneau de la Perle turquoise | Moine | Main secondaire | 75 | Rare | +8 CONC, +5 INT, +5 CONST, +4 CHA, +29 ARM |
| 512 | p11-103 | Anneau de la Fleur bleue | Sorcier | Main secondaire | 30 | Peu commun | +4 INT, +1 CONC, +2 CONST, +13 ARM |
| 513 | p11-104 | Anneau de la Petite gemme | Archer | Main secondaire | 30 | Peu commun | +3 DEX, +2 FOR, +2 CONST, +23 ARM |
| 514 | p11-105 | Anneau du Disque de feu | Sorcier | Main secondaire | 30 | Peu commun | +2 INT, +3 CONC, +2 CONST, +13 ARM |
| 515 | p11-106 | Anneau du Sceau rose | Moine | Main secondaire | 30 | Peu commun | +2 CONC, +2 INT, +2 CONST, +1 CHA, +28 ARM |
| 516 | p11-108 | Collier des Griffes de givre | Sorcier | Cou | 125 | Épique | +27 INT, +17 CONC |
| 517 | p11-109 | Pendentif du Cadre d’or | Moine | Cou | 75 | Rare | +9 CONC, +7 INT, +6 CHA |
| 518 | p11-110 | Pendentif de la Serre écarlate | Guerrier | Cou | 30 | Peu commun | +3 FOR, +2 DEX, +2 CHA |
| 519 | p11-111 | Pendentif du Galet de jade | Sorcier | Cou | 75 | Rare | +10 INT, +12 CONC |
| 520 | p11-112 | Pendentif du Carré rose | Archer | Cou | 30 | Peu commun | +4 DEX, +3 FOR |
| 521 | p11-113 | Pendentif de la Flamme sertie | Sorcier | Cou | 125 | Épique | +28 INT, +16 CONC |
| 522 | p11-114 | Collier des Perles de jade | Moine | Cou | 75 | Rare | +11 CONC, +11 INT |
| 523 | p11-115 | Pendentif de la Pointe rouge | Sorcier | Cou | 30 | Peu commun | +4 INT, +3 CONC |
| 524 | p12-001 | Orbe du Coussin violet | Sorcier | Main secondaire | 30 | Peu commun | +2 INT, +3 CONC, +2 CONST, +13 ARM |
| 525 | p12-002 | Orbe des Cercles d’eau | Sorcier | Main secondaire | 30 | Peu commun | +2 INT, +3 CONC, +2 CONST, +13 ARM |
| 526 | p12-003 | Orbe de la Flamme vive | Sorcier | Main secondaire | 125 | Épique | +17 INT, +9 CONC, +18 CONST, +14 ARM |
| 527 | p12-004 | Prisme des Liens d’or | Moine | Main secondaire | 125 | Épique | +14 CONC, +12 INT, +18 CONST, +30 ARM |
| 528 | p12-005 | Miroir du Disque fendu | Sorcier | Main secondaire | 30 | Peu commun | +3 INT, +1 CONC, +3 CONST, +13 ARM |
| 529 | p12-006 | Masque de l’Écorce sèche | Moine | Tête | 30 | Peu commun | +3 CONC, +2 INT, +3 CONST, +25 ARM |
| 530 | p12-007 | Anneau du Crâne émeraude | Sorcier | Main secondaire | 75 | Rare | +12 INT, +5 CONC, +5 CONST, +13 ARM |
| 531 | p12-008 | Calice du Rubis liquide | Moine | Main secondaire | 75 | Rare | +12 CONC, +4 INT, +6 CONST, +29 ARM |
| 532 | p12-009 | Corne du Signal doré | Sorcier | Main secondaire | 75 | Rare | +11 INT, +6 CONC, +5 CONST, +13 ARM |
| 533 | p12-010 | Pyramide des Runes bleues | Sorcier | Main secondaire | 125 | Épique | +18 INT, +9 CONC, +17 CONST, +15 ARM |
| 534 | p12-011 | Crâne des Braises pâles | Sorcier | Main secondaire | 30 | Peu commun | +2 INT, +3 CONC, +2 CONST, +13 ARM |
| 535 | p12-012 | Œil du Trépied d’or | Moine | Main secondaire | 75 | Rare | +8 CONC, +5 INT, +9 CONST, +29 ARM |
| 536 | p12-013 | Orbe de l’Éclair suspendu | Sorcier | Main secondaire | 30 | Peu commun | +2 INT, +3 CONC, +2 CONST, +13 ARM |
| 537 | p12-014 | Talisman des Perles pourpres | Moine | Main secondaire | 75 | Rare | +7 CONC, +7 INT, +4 CONST, +4 CHA, +29 ARM |
| 538 | p12-015 | Miroir de la Main rouge | Sorcier | Main secondaire | 30 | Peu commun | +3 INT, +1 CONC, +3 CONST, +13 ARM |
| 539 | p12-016 | Masque de Porcelaine fendue | Sorcier | Tête | 30 | Peu commun | +5 INT, +1 CONC, +2 CONST, +11 ARM |
| 540 | p12-017 | Talisman des Plumes roses | Moine | Cou | 75 | Rare | +12 CONC, +10 INT |
| 541 | p12-018 | Pendentif du Cristal long | Sorcier | Cou | 125 | Épique | +21 INT, +14 CONC, +9 CHA |
| 542 | p12-019 | Collier du Crâne bleu | Sorcier | Cou | 30 | Peu commun | +3 INT, +4 CONC |
| 543 | p12-020 | Médaillon de la Pierre cachée | Sorcier | Cou | 30 | Peu commun | +5 INT, +2 CONC |
| 544 | p12-021 | Collier des Crocs liés | Moine | Cou | 30 | Peu commun | +3 CONC, +4 INT |
| 545 | p12-023 | Chapelet de la Lune violette | Moine | Cou | 125 | Épique | +27 CONC, +17 INT |
| 546 | p12-024 | Bâton de l’Orbe vivant | Moine | Arme | 30 | Peu commun | +9 CONC, +7 INT, +3 CHA |
| 547 | p12-025 | Coffret de la Perle verte | Sorcier | Main secondaire | 75 | Rare | +8 INT, +8 CONC, +6 CONST, +13 ARM |
| 548 | p12-026 | Pendentif du Losange azuré | Moine | Cou | 30 | Peu commun | +4 CONC, +3 INT |
| 549 | p12-027 | Pendentif de la Lune d’or | Sorcier | Cou | 125 | Épique | +22 INT, +22 CONC |
| 550 | p12-028 | Pendentif de la Spirale violette | Sorcier | Cou | 30 | Peu commun | +3 INT, +2 CONC, +2 CHA |
| 551 | p12-029 | Pendentif du Cercle d’ambre | Moine | Cou | 30 | Peu commun | +4 CONC, +3 INT |
| 552 | p12-030 | Baguette de la Feuille captive | Moine | Arme | 30 | Peu commun | +9 CONC, +7 INT, +3 CHA |
| 553 | p12-031 | Prisme de l’Œil bleu | Sorcier | Main secondaire | 125 | Épique | +16 INT, +10 CONC, +9 CONST, +9 CHA, +14 ARM |
| 554 | p12-032 | Couronne de la Pierre rouge | Sorcier | Tête | 175 | Légendaire | +38 INT, +17 CONC, +19 CONST, +12 ARM |
| 555 | p12-033 | Baguette des Éclats violets | Sorcier | Arme | 125 | Épique | +69 INT, +40 CONC |
| 556 | p12-034 | Baguette de la Pointe froide | Sorcier | Arme | 30 | Peu commun | +12 INT, +7 CONC |
| 557 | p12-035 | Sceptre de la Perle rouge | Sorcier | Arme | 75 | Rare | +27 INT, +29 CONC |
| 558 | p12-036 | Baguette du Souffle vert | Moine | Arme | 30 | Peu commun | +13 CONC, +6 INT |
| 559 | p12-037 | Masque de la Pierre fendue | Moine | Tête | 30 | Peu commun | +3 CONC, +2 INT, +3 CONST, +25 ARM |
| 560 | p12-038 | Baguette du Cristal taillé | Sorcier | Arme | 125 | Épique | +51 INT, +36 CONC, +22 CHA |
| 561 | p12-039 | Collier des Trois runes | Moine | Cou | 125 | Épique | +29 CONC, +15 INT |
| 562 | p12-040 | Baguette de l’Orbe lunaire | Sorcier | Arme | 30 | Peu commun | +11 INT, +5 CONC, +3 CHA |
| 563 | p12-041 | Diadème de la Pierre pourpre | Sorcier | Tête | 30 | Peu commun | +3 INT, +3 CONC, +2 CONST, +11 ARM |
| 564 | p12-042 | Masque des Plumes vives | Moine | Tête | 75 | Rare | +11 CONC, +5 INT, +7 CONST, +26 ARM |
| 565 | p12-043 | Flambeau du Crâne de cuivre | Sorcier | Main secondaire | 30 | Peu commun | +2 INT, +3 CONC, +2 CONST, +13 ARM |
| 566 | p12-044 | Grimoire de l’Œil de cuivre | Sorcier | Main secondaire | 30 | Peu commun | +2 INT, +2 CONC, +2 CONST, +1 CHA, +14 ARM |
| 567 | p12-045 | Reliquaire des Cinq pierres | Sorcier | Main secondaire | 30 | Peu commun | +2 INT, +2 CONC, +3 CONST, +13 ARM |
| 568 | p12-046 | Cartes du Soleil gravé | Sorcier | Main secondaire | 30 | Peu commun | +3 INT, +2 CONC, +2 CONST, +13 ARM |
| 569 | p12-047 | Lanterne du Cristal rose | Sorcier | Main secondaire | 125 | Épique | +23 INT, +10 CONC, +11 CONST, +14 ARM |
| 570 | p12-048 | Coupe des Éclats violets | Moine | Main secondaire | 125 | Épique | +20 CONC, +11 INT, +13 CONST, +30 ARM |
| 571 | p12-049 | Disque des Gemmes serties | Moine | Main secondaire | 30 | Peu commun | +3 CONC, +2 INT, +1 CONST, +1 CHA, +28 ARM |
| 572 | p12-050 | Orbe du Vide pourpre | Sorcier | Main secondaire | 30 | Peu commun | +2 INT, +3 CONC, +2 CONST, +13 ARM |
| 573 | p13-001 | Rondache des Planches brutes | Archer | Main secondaire | 30 | Peu commun | +4 DEX, +1 FOR, +2 CONST, +23 ARM |
| 574 | p13-002 | Rondache des Pointes grises | Guerrier | Main secondaire | 30 | Peu commun | +2 FOR, +2 DEX, +3 CONST, +78 ARM |
| 575 | p13-003 | Rondache de la Peau rouge | Guerrier | Main secondaire | 30 | Peu commun | +2 FOR, +2 DEX, +2 CONST, +1 CHA, +78 ARM |
| 576 | p13-004 | Rondache du Bois cerclé | Archer | Main secondaire | 10 | Commun | +1 DEX, +1 FOR, +22 ARM |
| 577 | p13-005 | Rondache du Moyeu de cuivre | Guerrier | Main secondaire | 30 | Peu commun | +3 FOR, +2 DEX, +2 CONST, +78 ARM |
| 578 | p13-006 | Rondache des Perles bleues | Guerrier | Main secondaire | 75 | Rare | +6 FOR, +6 DEX, +6 CONST, +4 CHA, +80 ARM |
| 579 | p13-007 | Rondache du Verre cramoisi | Guerrier | Main secondaire | 30 | Peu commun | +1 FOR, +2 DEX, +4 CONST, +78 ARM |
| 580 | p13-008 | Rondache des Gravures d’argent | Guerrier | Main secondaire | 75 | Rare | +9 FOR, +5 DEX, +8 CONST, +80 ARM |
| 581 | p13-009 | Écu du Bois clouté | Guerrier | Main secondaire | 10 | Commun | +1 FOR, +1 CONST, +61 ARM |
| 582 | p13-010 | Rondache de l’Étoile d’acier | Guerrier | Main secondaire | 30 | Peu commun | +2 FOR, +1 DEX, +4 CONST, +78 ARM |
| 583 | p13-011 | Bouclier des Nervures turquoise | Guerrier | Main secondaire | 30 | Peu commun | +2 FOR, +1 DEX, +4 CONST, +78 ARM |
| 584 | p13-012 | Bouclier des Plaques rivetées | Guerrier | Main secondaire | 30 | Peu commun | +4 FOR, +1 DEX, +2 CONST, +78 ARM |
| 585 | p13-013 | Écu de l’Aile solaire | Guerrier | Main secondaire | 125 | Épique | +25 FOR, +8 DEX, +11 CONST, +82 ARM |
| 586 | p13-014 | Bouclier du Visage azuré | Guerrier | Main secondaire | 30 | Peu commun | +2 FOR, +1 DEX, +4 CONST, +78 ARM |
| 587 | p13-015 | Écu des Planches blondes | Guerrier | Main secondaire | 30 | Peu commun | +2 FOR, +1 DEX, +4 CONST, +78 ARM |
| 588 | p13-016 | Écu du Front de fer | Guerrier | Main secondaire | 30 | Peu commun | +2 FOR, +2 DEX, +3 CONST, +78 ARM |
| 589 | p13-017 | Écu du Bronze poli | Guerrier | Main secondaire | 30 | Peu commun | +4 FOR, +1 DEX, +2 CONST, +78 ARM |
| 590 | p13-018 | Rondache des Runes vertes | Archer | Main secondaire | 125 | Épique | +14 DEX, +18 FOR, +12 CONST, +30 ARM |
| 591 | p13-019 | Écu du Blason couronné | Guerrier | Main secondaire | 30 | Peu commun | +2 FOR, +1 DEX, +4 CONST, +78 ARM |
| 592 | p13-020 | Écu des Lys argentés | Guerrier | Main secondaire | 75 | Rare | +5 FOR, +5 DEX, +12 CONST, +80 ARM |
| 593 | p13-021 | Écu du Grand arbre | Archer | Main secondaire | 30 | Peu commun | +2 DEX, +3 FOR, +2 CONST, +23 ARM |
| 594 | p13-022 | Rondache de l’Orbe bleu | Guerrier | Main secondaire | 30 | Peu commun | +2 FOR, +2 DEX, +2 CONST, +1 CHA, +78 ARM |
| 595 | p13-023 | Écu des Bandes rouges | Guerrier | Main secondaire | 30 | Peu commun | +3 FOR, +2 DEX, +2 CONST, +78 ARM |
| 596 | p13-024 | Écu du Soleil gravé | Guerrier | Main secondaire | 30 | Peu commun | +2 FOR, +1 DEX, +4 CONST, +78 ARM |
| 597 | p13-025 | Pavois des Traverses de fer | Guerrier | Main secondaire | 30 | Peu commun | +3 FOR, +2 DEX, +2 CONST, +78 ARM |
| 598 | p13-026 | Rondache de la Fleur verte | Guerrier | Main secondaire | 30 | Peu commun | +4 FOR, +1 DEX, +2 CONST, +78 ARM |
| 599 | p13-027 | Rondache du Cœur gris | Guerrier | Main secondaire | 30 | Peu commun | +3 FOR, +2 DEX, +2 CONST, +78 ARM |
| 600 | p13-028 | Écu de l’Œil ardent | Guerrier | Main secondaire | 30 | Peu commun | +4 FOR, +1 DEX, +2 CONST, +78 ARM |
| 601 | p13-029 | Écu de la Griffe de bronze | Guerrier | Main secondaire | 30 | Peu commun | +3 FOR, +2 DEX, +2 CONST, +78 ARM |
| 602 | p13-030 | Pavois de la Pointe sombre | Guerrier | Main secondaire | 30 | Peu commun | +2 FOR, +1 DEX, +4 CONST, +78 ARM |
| 603 | p13-031 | Pavois du Fer mat | Guerrier | Main secondaire | 30 | Peu commun | +2 FOR, +1 DEX, +4 CONST, +78 ARM |
| 604 | p13-032 | Rondache des Planches rouges | Guerrier | Main secondaire | 30 | Peu commun | +2 FOR, +1 DEX, +4 CONST, +78 ARM |
| 605 | p13-033 | Écu de la Tête de lion | Guerrier | Main secondaire | 30 | Peu commun | +3 FOR, +2 DEX, +2 CONST, +78 ARM |
| 606 | p13-034 | Pavois du Bois simple | Archer | Main secondaire | 10 | Commun | +1 DEX, +1 CONST, +22 ARM |
| 607 | p13-035 | Rondache du Cerclage brun | Guerrier | Main secondaire | 10 | Commun | +1 DEX, +1 CONST, +61 ARM |
| 608 | p13-036 | Rondache de la Croix turquoise | Guerrier | Main secondaire | 30 | Peu commun | +4 FOR, +1 DEX, +2 CONST, +78 ARM |
| 609 | p13-037 | Pavois des Volutes de cuivre | Guerrier | Main secondaire | 30 | Peu commun | +3 FOR, +2 DEX, +2 CONST, +78 ARM |
| 610 | p13-038 | Rondache des Crocs clairs | Guerrier | Main secondaire | 30 | Peu commun | +4 FOR, +1 DEX, +2 CONST, +78 ARM |
| 611 | p13-039 | Écu de la Fleur sombre | Guerrier | Main secondaire | 30 | Peu commun | +2 FOR, +1 DEX, +4 CONST, +78 ARM |
| 612 | p13-040 | Écu de l’Écaille d’ambre | Guerrier | Main secondaire | 30 | Peu commun | +3 FOR, +2 DEX, +2 CONST, +78 ARM |
| 613 | p13-041 | Écu des Losanges violets | Guerrier | Main secondaire | 30 | Peu commun | +2 FOR, +2 DEX, +3 CONST, +78 ARM |
| 614 | p13-042 | Écu du Lion solaire | Guerrier | Main secondaire | 125 | Épique | +11 FOR, +10 DEX, +23 CONST, +82 ARM |
| 615 | p13-043 | Bouclier du Diamant de jade | Guerrier | Main secondaire | 75 | Rare | +7 FOR, +3 DEX, +12 CONST, +80 ARM |
| 616 | p13-044 | Bouclier du Bois effilé | Guerrier | Main secondaire | 10 | Commun | +1 FOR, +1 CONST, +61 ARM |
| 617 | p13-045 | Bouclier de la Couronne royale | Guerrier | Main secondaire | 175 | Légendaire | +25 FOR, +23 DEX, +26 CONST, +85 ARM |
| 618 | p13-046 | Écu de la Gemme jaune | Guerrier | Main secondaire | 30 | Peu commun | +2 FOR, +1 DEX, +4 CONST, +78 ARM |
| 619 | p13-047 | Écu des Runes de braise | Guerrier | Main secondaire | 125 | Épique | +13 FOR, +8 DEX, +23 CONST, +82 ARM |
| 620 | p13-048 | Rondache de l’Étoile violette | Guerrier | Main secondaire | 30 | Peu commun | +4 FOR, +1 DEX, +2 CONST, +78 ARM |
| 621 | p13-049 | Rondache des Griffes d’ivoire | Guerrier | Main secondaire | 75 | Rare | +6 FOR, +6 DEX, +6 CONST, +4 CHA, +80 ARM |
| 622 | p13-050 | Écu du Soleil de cristal | Guerrier | Main secondaire | 125 | Épique | +12 FOR, +9 DEX, +23 CONST, +82 ARM |
| 623 | p14-001 | Gants du Cuir souple | Archer | Main secondaire | 10 | Commun | +1 DEX, +1 FOR, +22 ARM |
| 624 | p14-002 | Manchettes des Galons rouges | Archer | Main secondaire | 30 | Peu commun | +3 DEX, +2 FOR, +2 CONST, +23 ARM |
| 625 | p14-003 | Brassards du Bord fourré | Archer | Main secondaire | 30 | Peu commun | +3 DEX, +2 FOR, +2 CONST, +23 ARM |
| 626 | p14-004 | Brassards des Lacets verts | Moine | Main secondaire | 30 | Peu commun | +2 CONC, +2 INT, +3 CONST, +28 ARM |
| 627 | p14-005 | Gants des Poignets rouges | Archer | Main secondaire | 30 | Peu commun | +2 DEX, +3 FOR, +2 CONST, +23 ARM |
| 628 | p14-006 | Mitaines des Coutures brunes | Archer | Main secondaire | 125 | Épique | +25 DEX, +8 FOR, +11 CONST, +30 ARM |
| 629 | p14-007 | Brassards des Boucles bleues | Guerrier | Main secondaire | 30 | Peu commun | +2 FOR, +2 DEX, +2 CONST, +1 CHA, +78 ARM |
| 630 | p14-008 | Manchettes du Rubis doré | Guerrier | Main secondaire | 75 | Rare | +6 FOR, +4 DEX, +12 CONST, +80 ARM |
| 631 | p14-009 | Brassards des Deux sangles | Guerrier | Main secondaire | 30 | Peu commun | +3 FOR, +2 DEX, +2 CONST, +78 ARM |
| 632 | p14-010 | Gants des Broderies noires | Guerrier | Main secondaire | 30 | Peu commun | +2 FOR, +2 DEX, +2 CONST, +1 CHA, +78 ARM |
| 633 | p14-011 | Gants des Lamelles de bois | Guerrier | Main secondaire | 10 | Commun | +1 FOR, +1 CONST, +61 ARM |
| 634 | p14-012 | Manchettes des Plis violets | Guerrier | Main secondaire | 30 | Peu commun | +4 FOR, +1 DEX, +2 CONST, +78 ARM |
| 635 | p14-013 | Manchettes des Nœuds rouges | Guerrier | Main secondaire | 30 | Peu commun | +2 FOR, +1 DEX, +4 CONST, +78 ARM |
| 636 | p14-014 | Bracelets des Gemmes turquoise | Guerrier | Main secondaire | 30 | Peu commun | +2 FOR, +2 DEX, +2 CONST, +1 CHA, +78 ARM |
| 637 | p14-015 | Gants des Écailles de cuivre | Sorcier | Main secondaire | 30 | Peu commun | +3 INT, +1 CONC, +3 CONST, +13 ARM |
| 638 | p14-016 | Brassards du Rameau d’or | Moine | Main secondaire | 75 | Rare | +11 CONC, +5 INT, +6 CONST, +29 ARM |
| 639 | p14-017 | Gants des Plaques de jade | Sorcier | Main secondaire | 75 | Rare | +8 INT, +5 CONC, +9 CONST, +13 ARM |
| 640 | p14-018 | Brassards des Fourrures fauves | Sorcier | Main secondaire | 30 | Peu commun | +3 INT, +2 CONC, +2 CONST, +13 ARM |
| 641 | p14-019 | Manchettes des Plis d’or | Moine | Main secondaire | 75 | Rare | +10 CONC, +5 INT, +7 CONST, +29 ARM |
| 642 | p14-020 | Gants des Clous violets | Guerrier | Main secondaire | 30 | Peu commun | +2 FOR, +1 DEX, +4 CONST, +78 ARM |
| 643 | p14-021 | Gants du Poignet d’acier | Guerrier | Main secondaire | 30 | Peu commun | +3 FOR, +2 DEX, +2 CONST, +78 ARM |
| 644 | p14-022 | Brassards des Clous fourrés | Guerrier | Main secondaire | 30 | Peu commun | +2 FOR, +1 DEX, +4 CONST, +78 ARM |
| 645 | p14-023 | Gantelets du Fer lisse | Guerrier | Main secondaire | 30 | Peu commun | +2 FOR, +1 DEX, +4 CONST, +78 ARM |
| 646 | p14-024 | Brassards des Runes noires | Archer | Main secondaire | 125 | Épique | +14 DEX, +12 FOR, +9 CONST, +9 CHA, +30 ARM |
| 647 | p14-025 | Gantelets des Griffes dorées | Archer | Main secondaire | 75 | Rare | +7 DEX, +6 FOR, +9 CONST, +23 ARM |
| 648 | p14-026 | Brassards des Rivets rouges | Archer | Main secondaire | 30 | Peu commun | +2 DEX, +2 FOR, +2 CONST, +1 CHA, +23 ARM |
| 649 | p14-027 | Brassards des Plaques sylvestres | Archer | Main secondaire | 30 | Peu commun | +4 DEX, +1 FOR, +2 CONST, +23 ARM |
| 650 | p14-028 | Manchettes des Liens safran | Archer | Main secondaire | 30 | Peu commun | +2 DEX, +3 FOR, +2 CONST, +23 ARM |
| 651 | p14-029 | Brassards des Courbes azurées | Moine | Main secondaire | 30 | Peu commun | +2 CONC, +2 INT, +3 CONST, +28 ARM |
| 652 | p14-030 | Brassards des Cristaux roses | Moine | Main secondaire | 30 | Peu commun | +2 CONC, +2 INT, +3 CONST, +28 ARM |
| 653 | p14-031 | Gants de la Plaque de bronze | Moine | Main secondaire | 30 | Peu commun | +2 CONC, +2 INT, +3 CONST, +28 ARM |
| 654 | p14-032 | Gantelets des Arêtes rouges | Moine | Main secondaire | 30 | Peu commun | +1 CONC, +4 INT, +2 CONST, +28 ARM |
| 655 | p14-033 | Gants du Bord ivoire | Sorcier | Main secondaire | 75 | Rare | +7 INT, +6 CONC, +9 CONST, +13 ARM |
| 656 | p14-034 | Gants des Plaques rivetées | Sorcier | Main secondaire | 30 | Peu commun | +4 INT, +1 CONC, +2 CONST, +13 ARM |
| 657 | p14-035 | Gants des Épaisses pièces d’or | Archer | Main secondaire | 75 | Rare | +8 DEX, +8 FOR, +6 CONST, +23 ARM |
| 658 | p14-036 | Brassards du Cuivre gravé | Guerrier | Main secondaire | 30 | Peu commun | +2 FOR, +1 DEX, +4 CONST, +78 ARM |
| 659 | p14-037 | Gants de la Bride de bronze | Guerrier | Main secondaire | 30 | Peu commun | +2 FOR, +2 DEX, +2 CONST, +1 CHA, +78 ARM |
| 660 | p14-038 | Gantelets des Doigts d’argent | Guerrier | Main secondaire | 75 | Rare | +11 FOR, +5 DEX, +6 CONST, +80 ARM |
| 661 | p14-039 | Gants du Sceau flamboyant | Guerrier | Main secondaire | 30 | Peu commun | +3 FOR, +2 DEX, +2 CONST, +78 ARM |
| 662 | p14-040 | Brassards des Bandes d’acier | Guerrier | Main secondaire | 30 | Peu commun | +4 FOR, +1 DEX, +2 CONST, +78 ARM |
| 663 | p14-041 | Gants des Poignets pourpres | Guerrier | Main secondaire | 30 | Peu commun | +2 FOR, +2 DEX, +2 CONST, +1 CHA, +78 ARM |
| 664 | p14-042 | Gants des Gemmes cramoisies | Guerrier | Main secondaire | 30 | Peu commun | +4 FOR, +1 DEX, +2 CONST, +78 ARM |
| 665 | p14-043 | Gants des Liens bleus | Moine | Main secondaire | 30 | Peu commun | +4 CONC, +1 INT, +2 CONST, +28 ARM |
| 666 | p14-044 | Gants des Boucles solaires | Sorcier | Main secondaire | 125 | Épique | +14 INT, +18 CONC, +12 CONST, +14 ARM |
| 667 | p14-045 | Brassards des Plaques azurées | Sorcier | Main secondaire | 30 | Peu commun | +2 INT, +3 CONC, +2 CONST, +13 ARM |
| 668 | p14-046 | Gantelets du Poignet clair | Sorcier | Main secondaire | 30 | Peu commun | +2 INT, +2 CONC, +3 CONST, +13 ARM |
| 669 | p14-047 | Gants de la Broderie verte | Sorcier | Main secondaire | 30 | Peu commun | +2 INT, +2 CONC, +3 CONST, +13 ARM |
| 670 | p14-048 | Gants des Lacets de voyage | Sorcier | Main secondaire | 30 | Peu commun | +4 INT, +1 CONC, +2 CONST, +13 ARM |
| 671 | p14-049 | Gants de la Pierre mauve | Sorcier | Main secondaire | 30 | Peu commun | +4 INT, +1 CONC, +2 CONST, +13 ARM |
| 672 | p14-050 | Gants des Perles d’ambre | Moine | Main secondaire | 75 | Rare | +5 CONC, +11 INT, +6 CONST, +29 ARM |
| 673 | p15-001 | Hache des Deux tranchants | Guerrier | Arme | 30 | Peu commun | +13 FOR, +6 DEX |
| 674 | p15-002 | Hache des Plaques de bronze | Guerrier | Arme | 30 | Peu commun | +14 FOR, +5 DEX |
| 675 | p15-003 | Hache du Croissant d’or | Guerrier | Arme | 75 | Rare | +35 FOR, +15 DEX, +6 CHA |
| 676 | p15-004 | Hache de l’Acier bleui | Guerrier | Arme | 30 | Peu commun | +14 FOR, +5 DEX |
| 677 | p15-005 | Hache du Fer en braise | Guerrier | Arme | 30 | Peu commun | +13 FOR, +4 DEX, +2 CHA |
| 678 | p15-006 | Hallebarde du Soleil étroit | Guerrier | Arme | 30 | Peu commun | +12 FOR, +7 DEX |
| 679 | p15-007 | Hallebarde du Fer gris | Guerrier | Arme | 30 | Peu commun | +10 FOR, +9 DEX |
| 680 | p15-008 | Hallebarde des Arêtes rouges | Guerrier | Arme | 30 | Peu commun | +10 FOR, +9 DEX |
| 681 | p15-009 | Hallebarde du Lien de cuir | Guerrier | Arme | 10 | Commun | +3 FOR, +2 DEX |
| 682 | p15-010 | Glaive de la Lame claire | Guerrier | Arme | 30 | Peu commun | +10 FOR, +9 DEX |
| 683 | p16-001 | Pantalon du Tissu ocre | Moine | Jambes | 5 | Commun | +1 CONST, +26 ARM |
| 684 | p16-002 | Pantalon des Chevilles fourrées | Moine | Jambes | 10 | Commun | +1 CONC, +1 INT, +1 CONST, +26 ARM |
| 685 | p16-003 | Pantalon du Liseré bleu | Archer | Jambes | 10 | Commun | +1 DEX, +1 FOR, +1 CONST, +26 ARM |
| 686 | p16-004 | Pantalon des Rivets rouges | Archer | Jambes | 20 | Commun | +2 DEX, +2 FOR, +2 CONST, +26 ARM |
| 687 | p16-005 | Pantalon des Bandes vertes | Archer | Jambes | 20 | Commun | +2 DEX, +2 FOR, +1 CONST, +1 CHA, +26 ARM |
| 688 | p16-006 | Chausses du Drap violet | Sorcier | Jambes | 20 | Commun | +2 INT, +2 CONC, +1 CONST, +1 CHA, +15 ARM |
| 689 | p16-007 | Pantalon des Coutures visibles | Archer | Jambes | 10 | Commun | +1 DEX, +1 FOR, +1 CONST, +26 ARM |
| 690 | p16-008 | Pantalon des Genoux renforcés | Guerrier | Jambes | 30 | Peu commun | +3 FOR, +2 DEX, +6 CONST, +93 ARM |
| 691 | p16-009 | Pantalon de l’Étoffe rousse | Moine | Jambes | 10 | Commun | +2 CONC, +1 CONST, +26 ARM |
| 692 | p16-012 | Chausses des Pans safran | Moine | Jambes | 20 | Commun | +2 CONC, +2 INT, +2 CONST, +33 ARM |
| 693 | p16-014 | Pantalon des Tassettes brunes | Archer | Jambes | 30 | Peu commun | +4 DEX, +3 FOR, +2 CONST, +2 CHA, +34 ARM |
| 694 | p16-015 | Pantalon du Cuir nocturne | Archer | Jambes | 30 | Peu commun | +6 DEX, +2 FOR, +3 CONST, +27 ARM |
| 695 | p16-016 | Grèves des Plaques courtes | Guerrier | Jambes | 50 | Rare | +6 FOR, +4 DEX, +12 CONST, +94 ARM |
| 696 | p16-017 | Pantalon des Rivets de cuivre | Archer | Jambes | 30 | Peu commun | +3 DEX, +4 FOR, +2 CONST, +2 CHA, +27 ARM |
| 697 | p16-018 | Pantalon des Écailles vertes | Archer | Jambes | 50 | Rare | +8 DEX, +6 FOR, +4 CONST, +4 CHA, +28 ARM |
| 698 | p16-019 | Grèves des Nervures d’or | Guerrier | Jambes | 100 | Rare | +15 FOR, +14 DEX, +16 CONST, +96 ARM |
| 699 | p16-020 | Grèves de la Nuit violette | Guerrier | Jambes | 75 | Rare | +14 FOR, +8 DEX, +12 CONST, +95 ARM |
| 700 | p16-021 | Chausses des Runes argentées | Sorcier | Jambes | 100 | Rare | +15 INT, +17 CONC, +13 CONST, +18 ARM |
| 701 | p16-022 | Chausses des Galons ivoire | Moine | Jambes | 50 | Rare | +8 CONC, +5 INT, +9 CONST, +34 ARM |
| 702 | p16-023 | Grèves des Cercles de fer | Guerrier | Jambes | 75 | Rare | +13 FOR, +9 DEX, +12 CONST, +95 ARM |
| 703 | p16-024 | Chausses de Mailles grises | Guerrier | Jambes | 50 | Rare | +5 FOR, +5 DEX, +12 CONST, +94 ARM |
| 704 | p16-025 | Chausses du Losange d’or | Sorcier | Jambes | 100 | Rare | +16 INT, +11 CONC, +18 CONST, +16 ARM |
| 705 | p16-026 | Grèves des Jambières croisées | Guerrier | Jambes | 75 | Rare | +19 FOR, +7 DEX, +8 CONST, +95 ARM |
| 706 | p16-027 | Pantalon des Brides écarlates | Guerrier | Jambes | 50 | Rare | +12 FOR, +4 DEX, +6 CONST, +94 ARM |
| 707 | p16-028 | Grèves des Plaques de nuit | Guerrier | Jambes | 100 | Rare | +23 FOR, +11 DEX, +11 CONST, +96 ARM |
| 708 | p16-029 | Pantalon des Boucles longues | Archer | Jambes | 30 | Peu commun | +4 DEX, +3 FOR, +2 CONST, +2 CHA, +27 ARM |
| 709 | p16-030 | Grèves des Lacets de bronze | Guerrier | Jambes | 50 | Rare | +12 FOR, +5 DEX, +5 CONST, +94 ARM |
| 710 | p16-031 | Pantalon des Genouillères turquoise | Archer | Jambes | 75 | Rare | +13 DEX, +12 FOR, +9 CONST, +28 ARM |
| 711 | p16-032 | Grèves des Mailles rouges | Guerrier | Jambes | 100 | Rare | +11 FOR, +10 DEX, +24 CONST, +96 ARM |
| 712 | p16-033 | Pantalon des Coutures de route | Archer | Jambes | 30 | Peu commun | +4 DEX, +4 FOR, +3 CONST, +27 ARM |
| 713 | p16-034 | Grèves des Pointes de cuivre | Guerrier | Jambes | 125 | Épique | +37 FOR, +12 DEX, +16 CONST, +98 ARM |
| 714 | p16-035 | Pantalon des Plaques tressées | Guerrier | Jambes | 75 | Rare | +10 FOR, +6 DEX, +18 CONST, +95 ARM |
| 715 | p16-036 | Grèves des Lisières vertes | Guerrier | Jambes | 125 | Épique | +35 FOR, +14 DEX, +16 CONST, +98 ARM |
| 716 | p16-037 | Grèves des Genoux sombres | Guerrier | Jambes | 100 | Rare | +13 FOR, +8 DEX, +24 CONST, +96 ARM |
| 717 | p16-038 | Chausses des Broderies rouges | Sorcier | Jambes | 100 | Rare | +13 INT, +19 CONC, +13 CONST, +16 ARM |
| 718 | p16-039 | Pantalon des Anneaux dorés | Moine | Jambes | 75 | Rare | +11 CONC, +9 INT, +7 CONST, +7 CHA, +35 ARM |
| 719 | p16-040 | Grèves du Fer poli | Guerrier | Jambes | 150 | Épique | +44 FOR, +15 DEX, +20 CONST, +99 ARM |
| 720 | p16-041 | Chausses des Broderies bleues | Sorcier | Jambes | 100 | Rare | +17 INT, +10 CONC, +9 CONST, +9 CHA, +16 ARM |
| 721 | p16-042 | Pantalon des Écailles de mousse | Archer | Jambes | 75 | Rare | +12 DEX, +8 FOR, +14 CONST, +28 ARM |
| 722 | p16-043 | Chausses des Runes violettes | Sorcier | Jambes | 125 | Épique | +21 INT, +18 CONC, +13 CONST, +13 CHA, +18 ARM |
| 723 | p16-044 | Chausses de la Soie verte | Moine | Jambes | 125 | Épique | +23 CONC, +16 INT, +26 CONST, +36 ARM |
| 724 | p16-045 | Grèves du Cuivre lisse | Guerrier | Jambes | 150 | Épique | +20 FOR, +17 DEX, +42 CONST, +99 ARM |
| 725 | p16-046 | Grèves du Drap cramoisi | Guerrier | Jambes | 150 | Épique | +21 FOR, +16 DEX, +42 CONST, +99 ARM |
| 726 | p16-047 | Grèves des Plaques indigo | Guerrier | Jambes | 175 | Légendaire | +57 FOR, +27 DEX, +28 CONST, +100 ARM |
| 727 | p16-049 | Pantalon des Pans de cuir | Archer | Jambes | 75 | Rare | +11 DEX, +14 FOR, +9 CONST, +28 ARM |
| 728 | p16-050 | Chausses du Bord écarlate | Sorcier | Jambes | 150 | Épique | +29 INT, +18 CONC, +16 CONST, +16 CHA, +16 ARM |
| 729 | p17-001 | Lance de la Pierre violette | Guerrier | Arme | 30 | Peu commun | +10 FOR, +9 DEX |
| 730 | p17-002 | Lance des Deux rivets | Guerrier | Arme | 30 | Peu commun | +10 FOR, +9 DEX |
| 731 | p17-003 | Lance du Fer facetté | Guerrier | Arme | 30 | Peu commun | +11 FOR, +5 DEX, +3 CHA |
| 732 | p17-004 | Lance du Tranchant azuré | Guerrier | Arme | 30 | Peu commun | +11 FOR, +5 DEX, +3 CHA |
| 733 | p17-005 | Lance du Rubis de cuivre | Guerrier | Arme | 75 | Rare | +36 FOR, +20 DEX |
| 734 | p17-006 | Lance des Crans de givre | Guerrier | Arme | 125 | Épique | +64 FOR, +31 DEX, +14 CHA |
| 735 | p17-007 | Lance de la Pointe cuivrée | Guerrier | Arme | 30 | Peu commun | +11 FOR, +6 DEX, +2 CHA |
| 736 | p17-008 | Lance des Branches bleues | Guerrier | Arme | 30 | Peu commun | +10 FOR, +9 DEX |
| 737 | p17-009 | Lance des Dents d’acier | Guerrier | Arme | 30 | Peu commun | +13 FOR, +6 DEX |
| 738 | p17-010 | Lance des Éclats de jade | Guerrier | Arme | 125 | Épique | +60 FOR, +49 DEX |
| 739 | p17-011 | Lance du Croissant violet | Guerrier | Arme | 30 | Peu commun | +11 FOR, +6 DEX, +2 CHA |
| 740 | p17-012 | Lance des Ailes d’or | Moine | Arme | 75 | Rare | +27 CONC, +20 INT, +9 CHA |
| 741 | p17-013 | Lance des Ailes de bronze | Guerrier | Arme | 75 | Rare | +32 FOR, +17 DEX, +7 CHA |
| 742 | p17-014 | Lance de la Cristalline verte | Guerrier | Arme | 125 | Épique | +59 FOR, +36 DEX, +14 CHA |
| 743 | p17-015 | Lance du Losange de cuivre | Guerrier | Arme | 30 | Peu commun | +9 FOR, +10 DEX |
| 744 | p17-016 | Lance de la Lame pourpre | Guerrier | Arme | 30 | Peu commun | +10 FOR, +9 DEX |
| 745 | p17-017 | Lance du Trait d’ivoire | Guerrier | Arme | 75 | Rare | +36 FOR, +20 DEX |
| 746 | p17-018 | Lance des Arêtes vertes | Guerrier | Arme | 30 | Peu commun | +10 FOR, +7 DEX, +2 CHA |
| 747 | p17-019 | Lance de la Flamme dorée | Guerrier | Arme | 125 | Épique | +55 FOR, +54 DEX |
| 748 | p17-020 | Lance du Fer rouge | Guerrier | Arme | 30 | Peu commun | +11 FOR, +5 DEX, +3 CHA |
| 749 | p17-021 | Lance de la Spirale d’or | Guerrier | Arme | 75 | Rare | +29 FOR, +27 DEX |
| 750 | p17-022 | Lance des Trois fils | Guerrier | Arme | 30 | Peu commun | +11 FOR, +8 DEX |
| 751 | p17-023 | Lance du Creux émeraude | Guerrier | Arme | 75 | Rare | +39 FOR, +17 DEX |
| 752 | p17-024 | Lance de la Vague turquoise | Guerrier | Arme | 30 | Peu commun | +11 FOR, +8 DEX |
| 753 | p17-025 | Lance des Ailes claires | Guerrier | Arme | 75 | Rare | +38 FOR, +18 DEX |
| 754 | p17-026 | Lance de la Pointe double | Guerrier | Arme | 30 | Peu commun | +11 FOR, +6 DEX, +2 CHA |
| 755 | p17-027 | Lance de l’Éclair bleu | Guerrier | Arme | 30 | Peu commun | +11 FOR, +6 DEX, +2 CHA |
| 756 | p17-028 | Lance du Croissant de lune | Moine | Arme | 125 | Épique | +52 CONC, +39 INT, +18 CHA |
| 757 | p17-029 | Lance des Plumes rouges | Guerrier | Arme | 75 | Rare | +33 FOR, +16 DEX, +7 CHA |
| 758 | p17-030 | Lance des Deux crochets | Guerrier | Arme | 30 | Peu commun | +11 FOR, +6 DEX, +2 CHA |
| 759 | p17-031 | Lance des Dents dorées | Guerrier | Arme | 75 | Rare | +31 FOR, +18 DEX, +7 CHA |
| 760 | p17-032 | Hallebarde des Liens de cuir | Guerrier | Arme | 10 | Commun | +3 FOR, +2 DEX |
| 761 | p17-033 | Lance du Fer évidé | Guerrier | Arme | 30 | Peu commun | +13 FOR, +6 DEX |
| 762 | p17-034 | Hallebarde des Ailes violettes | Guerrier | Arme | 75 | Rare | +31 FOR, +25 DEX |
| 763 | p17-035 | Lance de l’Orbe solaire | Guerrier | Arme | 125 | Épique | +59 FOR, +50 DEX |
| 764 | p17-036 | Lance de la Croix de jade | Guerrier | Arme | 75 | Rare | +39 FOR, +17 DEX |
| 765 | p17-037 | Lance de la Feuille dorée | Guerrier | Arme | 75 | Rare | +32 FOR, +24 DEX |
| 766 | p17-038 | Hallebarde des Tranchants sombres | Guerrier | Arme | 30 | Peu commun | +12 FOR, +7 DEX |
| 767 | p17-039 | Lance du Fil clair | Guerrier | Arme | 30 | Peu commun | +11 FOR, +8 DEX |
| 768 | p17-040 | Lance des Branches d’acier | Guerrier | Arme | 30 | Peu commun | +10 FOR, +9 DEX |
| 769 | p17-041 | Lance de l’Anneau rubis | Guerrier | Arme | 75 | Rare | +39 FOR, +17 DEX |
| 770 | p17-042 | Bâton du Soleil dentelé | Moine | Arme | 30 | Peu commun | +9 CONC, +7 INT, +3 CHA |
| 771 | p17-043 | Lance de la Courbe d’or | Guerrier | Arme | 75 | Rare | +28 FOR, +28 DEX |
| 772 | p17-044 | Lance du Talon gris | Guerrier | Arme | 30 | Peu commun | +10 FOR, +9 DEX |
| 773 | p17-045 | Lance de l’Orbe vert | Guerrier | Arme | 30 | Peu commun | +10 FOR, +9 DEX |
| 774 | p17-046 | Trident des Volutes dorées | Moine | Arme | 75 | Rare | +24 CONC, +23 INT, +9 CHA |
| 775 | p17-047 | Trident des Dents claires | Guerrier | Arme | 30 | Peu commun | +10 FOR, +9 DEX |
| 776 | p17-048 | Lance des Quatre rayons | Guerrier | Arme | 30 | Peu commun | +10 FOR, +9 DEX |
| 777 | p17-049 | Lance du Cercle de bronze | Guerrier | Arme | 30 | Peu commun | +11 FOR, +5 DEX, +3 CHA |
| 778 | p17-050 | Hallebarde du Cœur violet | Guerrier | Arme | 30 | Peu commun | +13 FOR, +6 DEX |
| 779 | p18-010 | Capuche du Lin safran | Moine | Tête | 30 | Peu commun | +3 CONC, +2 INT, +2 CONST, +1 CHA, +25 ARM |
| 780 | p18-012 | Capuche de la Bordure brune | Sorcier | Tête | 30 | Peu commun | +3 INT, +3 CONC, +2 CONST, +13 ARM |
| 781 | p18-013 | Casque du Cuir strié | Archer | Tête | 20 | Commun | +1 DEX, +2 FOR, +1 CONST, +20 ARM |
| 782 | p18-014 | Turban de la Perle de cuivre | Moine | Tête | 30 | Peu commun | +4 CONC, +2 INT, +2 CONST, +25 ARM |
| 783 | p18-016 | Chapeau de la Pointe rouge | Sorcier | Tête | 75 | Rare | +8 INT, +6 CONC, +5 CONST, +4 CHA, +11 ARM |
| 784 | p18-017 | Chapeau de la Plume grise | Archer | Tête | 50 | Rare | +6 DEX, +5 FOR, +4 CONST, +20 ARM |
| 785 | p18-018 | Capuche du Fil ivoire | Moine | Tête | 50 | Rare | +5 CONC, +4 INT, +6 CONST, +25 ARM |
| 786 | p18-019 | Capuche des Coutures de jade | Archer | Tête | 75 | Rare | +8 DEX, +5 FOR, +5 CONST, +5 CHA, +21 ARM |
| 787 | p18-020 | Capuche du Galon bleu | Sorcier | Tête | 75 | Rare | +7 INT, +10 CONC, +6 CONST, +11 ARM |
| 788 | p18-021 | Capuche de la Pierre rouge | Archer | Tête | 100 | Rare | +12 DEX, +6 FOR, +12 CONST, +21 ARM |
| 789 | p18-022 | Chapeau du Cabochon vert | Sorcier | Tête | 100 | Rare | +11 INT, +7 CONC, +6 CONST, +6 CHA, +12 ARM |
| 790 | p18-023 | Capuche de la Nuit mauve | Sorcier | Tête | 125 | Épique | +22 INT, +11 CONC, +11 CONST, +12 ARM |
| 791 | p18-024 | Cagoule du Masque d’argent | Guerrier | Tête | 30 | Peu commun | +2 FOR, +2 DEX, +4 CONST, +68 ARM |
| 792 | p18-026 | Casque des Plaques argentées | Guerrier | Tête | 30 | Peu commun | +3 FOR, +2 DEX, +3 CONST, +68 ARM |
| 793 | p18-027 | Casque de la Barre claire | Guerrier | Tête | 50 | Rare | +4 FOR, +3 DEX, +8 CONST, +70 ARM |
| 794 | p18-028 | Heaume du Front d’acier | Guerrier | Tête | 50 | Rare | +6 FOR, +4 DEX, +5 CONST, +70 ARM |
| 795 | p18-029 | Casque de la Crête rouge | Guerrier | Tête | 75 | Rare | +9 FOR, +6 DEX, +8 CONST, +70 ARM |
| 796 | p18-030 | Casque des Rivets gris | Guerrier | Tête | 75 | Rare | +6 FOR, +5 DEX, +12 CONST, +70 ARM |
| 797 | p18-031 | Heaume des Cornes brunes | Guerrier | Tête | 100 | Rare | +17 FOR, +5 DEX, +8 CONST, +71 ARM |
| 798 | p18-032 | Coiffe de Mailles serrées | Guerrier | Tête | 50 | Rare | +8 FOR, +3 DEX, +4 CONST, +70 ARM |
| 799 | p18-033 | Heaume du Joyau turquoise | Guerrier | Tête | 75 | Rare | +13 FOR, +4 DEX, +6 CONST, +70 ARM |
| 800 | p18-034 | Heaume des Cornes bleues | Guerrier | Tête | 100 | Rare | +16 FOR, +6 DEX, +8 CONST, +71 ARM |
| 801 | p18-035 | Cagoule du Casque sombre | Guerrier | Tête | 100 | Rare | +9 FOR, +5 DEX, +16 CONST, +71 ARM |
| 802 | p18-036 | Heaume du Masque de cuivre | Guerrier | Tête | 125 | Épique | +13 FOR, +8 DEX, +23 CONST, +72 ARM |
| 803 | p18-037 | Casque du Cabochon rouge | Guerrier | Tête | 125 | Épique | +16 FOR, +13 DEX, +15 CONST, +72 ARM |
| 804 | p18-038 | Heaume du Soleil noir | Guerrier | Tête | 100 | Rare | +8 FOR, +6 DEX, +16 CONST, +71 ARM |
| 805 | p18-039 | Heaume de la Croix dorée | Guerrier | Tête | 125 | Épique | +11 FOR, +10 DEX, +23 CONST, +72 ARM |
| 806 | p18-040 | Casque des Cornes de bronze | Guerrier | Tête | 150 | Épique | +16 FOR, +9 DEX, +28 CONST, +73 ARM |
| 807 | p18-041 | Heaume de la Fente droite | Guerrier | Tête | 150 | Épique | +15 FOR, +10 DEX, +28 CONST, +73 ARM |
| 808 | p18-042 | Casque des Arcs d’or | Guerrier | Tête | 150 | Épique | +27 FOR, +13 DEX, +13 CONST, +73 ARM |
| 809 | p18-043 | Heaume de la Pointe claire | Guerrier | Tête | 175 | Légendaire | +27 FOR, +21 DEX, +26 CONST, +74 ARM |
| 810 | p18-044 | Heaume du Galon solaire | Guerrier | Tête | 150 | Épique | +14 FOR, +11 DEX, +28 CONST, +73 ARM |
| 811 | p18-045 | Couronne des Mailles royales | Guerrier | Tête | 175 | Légendaire | +25 FOR, +23 DEX, +26 CONST, +74 ARM |
| 812 | p18-046 | Heaume de la Crinière rouge | Guerrier | Tête | 175 | Légendaire | +19 FOR, +16 DEX, +39 CONST, +74 ARM |
| 813 | p18-047 | Heaume du Cercle rubis | Guerrier | Tête | 175 | Légendaire | +22 FOR, +13 DEX, +39 CONST, +74 ARM |
| 814 | p18-048 | Casque de la Plaque ocre | Guerrier | Tête | 200 | Légendaire | +46 FOR, +18 DEX, +21 CONST, +74 ARM |
| 815 | p18-049 | Heaume du Dôme vert | Guerrier | Tête | 200 | Légendaire | +22 FOR, +18 DEX, +45 CONST, +74 ARM |
| 816 | p18-050 | Heaume des Flammes de cuivre | Guerrier | Tête | 200 | Légendaire | +49 FOR, +15 DEX, +21 CONST, +74 ARM |
| 817 | p19-001 | Épée du Pommeau clair | Guerrier | Arme | 5 | Commun | +2 FOR, +1 DEX |
| 818 | p19-002 | Épée du Soleil simple | Guerrier | Arme | 10 | Commun | +2 FOR, +3 DEX |
| 819 | p19-003 | Épée des Trois rivets | Guerrier | Arme | 10 | Commun | +3 FOR, +1 DEX, +1 CHA |
| 820 | p19-004 | Épée de la Garde sylvestre | Guerrier | Arme | 20 | Commun | +7 FOR, +3 DEX |
| 821 | p19-005 | Épée des Branches droites | Guerrier | Arme | 30 | Peu commun | +10 FOR, +9 DEX |
| 822 | p19-006 | Sabre du Lien cramoisi | Guerrier | Arme | 50 | Rare | +27 FOR, +11 DEX |
| 823 | p19-007 | Épée des Ailettes dorées | Guerrier | Arme | 30 | Peu commun | +11 FOR, +8 DEX |
| 824 | p19-008 | Rapière de la Garde azurée | Guerrier | Arme | 75 | Rare | +27 FOR, +29 DEX |
| 825 | p19-009 | Épée de la Boucle d’or | Guerrier | Arme | 50 | Rare | +21 FOR, +12 DEX, +5 CHA |
| 826 | p19-010 | Épée des Courbes d’argent | Guerrier | Arme | 50 | Rare | +22 FOR, +11 DEX, +5 CHA |
| 827 | p19-011 | Épée de la Garde bleuie | Guerrier | Arme | 75 | Rare | +30 FOR, +26 DEX |
| 828 | p19-012 | Rapière des Fils solaires | Guerrier | Arme | 50 | Rare | +24 FOR, +14 DEX |
| 829 | p19-013 | Épée du Bec de bronze | Guerrier | Arme | 30 | Peu commun | +12 FOR, +4 DEX, +3 CHA |
| 830 | p19-014 | Épée de la Corne rubis | Guerrier | Arme | 75 | Rare | +36 FOR, +20 DEX |
| 831 | p19-015 | Épée courte du Cuir brun | Guerrier | Arme | 10 | Commun | +3 FOR, +1 DEX, +1 CHA |
| 832 | p19-016 | Épée du Ruban bleu | Guerrier | Arme | 100 | Rare | +38 FOR, +37 DEX |
| 833 | p19-017 | Épée d’entraînement en bois | Guerrier | Arme | 5 | Commun | +2 FOR, +1 DEX |
| 834 | p19-018 | Épée du Tranchant dentelé | Guerrier | Arme | 100 | Rare | +44 FOR, +31 DEX |
| 835 | p19-019 | Épée de la Poignée verte | Guerrier | Arme | 125 | Épique | +62 FOR, +32 DEX, +15 CHA |
| 836 | p19-020 | Épée des Arêtes blondes | Guerrier | Arme | 100 | Rare | +42 FOR, +33 DEX |
| 837 | p19-021 | Épée du Fil de braise | Guerrier | Arme | 125 | Épique | +61 FOR, +48 DEX |
| 838 | p19-022 | Épée des Ailes du ciel | Guerrier | Arme | 125 | Épique | +76 FOR, +33 DEX |
| 839 | p19-023 | Épée de la Garde émeraude | Guerrier | Arme | 75 | Rare | +38 FOR, +18 DEX |
| 840 | p19-024 | Épée de la Nuit violette | Guerrier | Arme | 150 | Épique | +71 FOR, +60 DEX |
| 841 | p19-025 | Épée des Runes glacées | Guerrier | Arme | 150 | Épique | +69 FOR, +62 DEX |
| 842 | p19-026 | Épée de la Croix jaune | Guerrier | Arme | 125 | Épique | +66 FOR, +28 DEX, +15 CHA |
| 843 | p19-027 | Épée du Fil bleuté | Guerrier | Arme | 150 | Épique | +89 FOR, +42 DEX |
| 844 | p19-028 | Sabre du Lien blanc | Guerrier | Arme | 125 | Épique | +73 FOR, +36 DEX |
| 845 | p19-029 | Épée de la Lame crantée | Guerrier | Arme | 100 | Rare | +45 FOR, +30 DEX |
| 846 | p19-030 | Épée des Crocs écarlates | Guerrier | Arme | 175 | Légendaire | +100 FOR, +86 DEX |
| 847 | p19-031 | Épée du Triangle rouge | Guerrier | Arme | 150 | Épique | +76 FOR, +55 DEX |
| 848 | p19-032 | Épée du Sceau azuré | Guerrier | Arme | 150 | Épique | +92 FOR, +39 DEX |
| 849 | p19-033 | Épée des Gravures claires | Guerrier | Arme | 175 | Légendaire | +121 FOR, +65 DEX |
| 850 | p19-034 | Épée du Crâne de jade | Guerrier | Arme | 175 | Légendaire | +110 FOR, +76 DEX |
| 851 | p19-035 | Épée de la Garde cuivrée | Guerrier | Arme | 175 | Légendaire | +102 FOR, +84 DEX |
| 852 | p19-036 | Épée des Pointes sylvestres | Guerrier | Arme | 125 | Épique | +74 FOR, +35 DEX |
| 853 | p19-037 | Épée de la Perle violette | Guerrier | Arme | 175 | Légendaire | +106 FOR, +54 DEX, +26 CHA |
| 854 | p19-038 | Épée de la Plume froide | Guerrier | Arme | 150 | Épique | +88 FOR, +43 DEX |
| 855 | p19-039 | Épée de l’Orbe d’orage | Guerrier | Arme | 200 | Légendaire | +119 FOR, +94 DEX |
| 856 | p19-040 | Épée des Cornes roses | Guerrier | Arme | 175 | Légendaire | +112 FOR, +74 DEX |
| 857 | p19-041 | Épée de la Crinière ardente | Guerrier | Arme | 150 | Épique | +73 FOR, +58 DEX |
| 858 | p19-042 | Épée du Soleil violet | Guerrier | Arme | 175 | Légendaire | +108 FOR, +78 DEX |
| 859 | p19-043 | Épée du Culte des cornes | Guerrier | Arme | 200 | Légendaire | +126 FOR, +87 DEX |
| 860 | p19-044 | Épée du Cœur turquoise | Guerrier | Arme | 200 | Légendaire | +121 FOR, +92 DEX |
| 861 | p19-045 | Épée de l’Anneau rouge | Guerrier | Arme | 200 | Légendaire | +130 FOR, +83 DEX |
| 862 | p19-046 | Épée des Branches nocturnes | Guerrier | Arme | 150 | Épique | +75 FOR, +56 DEX |
| 863 | p19-047 | Épée du Losange d’ambre | Guerrier | Arme | 200 | Légendaire | +121 FOR, +62 DEX, +30 CHA |
| 864 | p19-048 | Épée de la Garde de jade | Guerrier | Arme | 175 | Légendaire | +106 FOR, +80 DEX |
| 865 | p19-049 | Épée de la Petite améthyste | Guerrier | Arme | 175 | Légendaire | +104 FOR, +82 DEX |
| 866 | p19-050 | Épée des Runes solaires | Guerrier | Arme | 200 | Légendaire | +128 FOR, +55 DEX, +30 CHA |
| 867 | p20-001 | Bâton de la Jeune pousse | Moine | Arme | 5 | Commun | +2 CONC, +1 INT |
| 868 | p20-004 | Bâton de la Sève claire | Moine | Arme | 20 | Commun | +5 CONC, +4 INT, +1 CHA |
| 869 | p20-005 | Bâton de la Branche ardente | Sorcier | Arme | 20 | Commun | +7 INT, +3 CONC |
| 870 | p20-006 | Bâton des Cristaux flottants | Sorcier | Arme | 75 | Rare | +28 INT, +17 CONC, +11 CHA |
| 871 | p20-007 | Bâton de la Gemme sylvestre | Moine | Arme | 50 | Rare | +19 CONC, +13 INT, +6 CHA |
| 872 | p20-008 | Bâton des Ailes solaires | Moine | Arme | 50 | Rare | +25 CONC, +13 INT |
| 873 | p20-009 | Bâton des Cercles de givre | Sorcier | Arme | 75 | Rare | +22 INT, +34 CONC |
| 874 | p20-010 | Bâton du Crâne bleu | Sorcier | Arme | 50 | Rare | +20 INT, +11 CONC, +7 CHA |
| 875 | p20-011 | Bâton de l’Ambre taillé | Sorcier | Arme | 30 | Peu commun | +10 INT, +9 CONC |
| 876 | p20-012 | Bâton des Orbites d’or | Moine | Arme | 100 | Rare | +37 CONC, +38 INT |
| 877 | p20-013 | Bâton de la Perle verte | Moine | Arme | 30 | Peu commun | +9 CONC, +7 INT, +3 CHA |
| 878 | p20-014 | Bâton des Spirales azurées | Sorcier | Arme | 75 | Rare | +30 INT, +26 CONC |
| 879 | p20-015 | Bâton de la Flamme rose | Sorcier | Arme | 75 | Rare | +36 INT, +20 CONC |
| 880 | p20-016 | Bâton de l’Éclair turquoise | Sorcier | Arme | 100 | Rare | +41 INT, +20 CONC, +14 CHA |
| 881 | p20-017 | Bâton des Os suspendus | Sorcier | Arme | 50 | Rare | +23 INT, +15 CONC |
| 882 | p20-018 | Bâton de la Fleur de cuivre | Moine | Arme | 50 | Rare | +18 CONC, +14 INT, +6 CHA |
| 883 | p20-019 | Bâton de la Pierre rouge | Sorcier | Arme | 30 | Peu commun | +11 INT, +8 CONC |
| 884 | p20-020 | Bâton du Crâne des bois | Sorcier | Arme | 75 | Rare | +32 INT, +24 CONC |
| 885 | p20-021 | Bâton de l’Œil bleu | Sorcier | Arme | 100 | Rare | +38 INT, +23 CONC, +14 CHA |
| 886 | p20-022 | Bâton de la Grosse perle rouge | Sorcier | Arme | 75 | Rare | +26 INT, +30 CONC |
| 887 | p20-023 | Bâton du Crâne cornu | Sorcier | Arme | 100 | Rare | +41 INT, +21 CONC, +13 CHA |
| 888 | p20-024 | Bâton du Croissant de glace | Sorcier | Arme | 125 | Épique | +49 INT, +47 CONC, +13 CHA |
| 889 | p20-025 | Bâton de la Couronne azurée | Sorcier | Arme | 125 | Épique | +50 INT, +59 CONC |
| 890 | p20-026 | Bâton de l’Émeraude solaire | Moine | Arme | 150 | Épique | +89 CONC, +42 INT |
| 891 | p20-027 | Bâton du Disque améthyste | Sorcier | Arme | 125 | Épique | +53 INT, +56 CONC |
| 892 | p20-028 | Bâton des Liens d’argent | Sorcier | Arme | 75 | Rare | +27 INT, +19 CONC, +10 CHA |
| 893 | p20-029 | Bâton du Prisme turquoise | Sorcier | Arme | 150 | Épique | +70 INT, +35 CONC, +26 CHA |
| 894 | p20-030 | Bâton des Cornes liées | Sorcier | Arme | 100 | Rare | +39 INT, +23 CONC, +13 CHA |
| 895 | p20-031 | Bâton du Croissant d’or | Moine | Arme | 125 | Épique | +53 CONC, +56 INT |
| 896 | p20-032 | Bâton de la Spirale rouge | Sorcier | Arme | 125 | Épique | +48 INT, +61 CONC |
| 897 | p20-033 | Bâton des Petits prismes | Sorcier | Arme | 100 | Rare | +35 INT, +40 CONC |
| 898 | p20-034 | Bâton de la Pointe solaire | Moine | Arme | 150 | Épique | +72 CONC, +59 INT |
| 899 | p20-035 | Bâton de la Pierre des marées | Sorcier | Arme | 100 | Rare | +40 INT, +35 CONC |
| 900 | p20-036 | Bâton du Verre ambré | Sorcier | Arme | 75 | Rare | +24 INT, +32 CONC |
| 901 | p20-037 | Bâton des Plumes des landes | Moine | Arme | 100 | Rare | +38 CONC, +37 INT |
| 902 | p20-038 | Bâton du Bois embrasé | Sorcier | Arme | 150 | Épique | +77 INT, +36 CONC, +18 CHA |
| 903 | p20-039 | Bâton des Éclats pourpres | Sorcier | Arme | 175 | Légendaire | +100 INT, +86 CONC |
| 904 | p20-040 | Bâton du Sceau vert | Moine | Arme | 125 | Épique | +71 CONC, +38 INT |
| 905 | p20-041 | Bâton de la Lune rubis | Sorcier | Arme | 150 | Épique | +75 INT, +56 CONC |
| 906 | p20-042 | Bâton des Plumes du ciel | Moine | Arme | 175 | Légendaire | +102 CONC, +84 INT |
| 907 | p20-043 | Bâton des Cornes anciennes | Moine | Arme | 150 | Épique | +63 CONC, +47 INT, +21 CHA |
| 908 | p20-044 | Bâton de la Courbe solaire | Moine | Arme | 175 | Légendaire | +117 CONC, +69 INT |
| 909 | p20-045 | Bâton de la Sphère d’eau | Sorcier | Arme | 150 | Épique | +59 INT, +72 CONC |
| 910 | p20-046 | Bâton des Cercles turquoise | Sorcier | Arme | 175 | Légendaire | +119 INT, +67 CONC |
| 911 | p20-047 | Bâton du Cœur nocturne | Sorcier | Arme | 175 | Légendaire | +102 INT, +84 CONC |
| 912 | p20-048 | Bâton des Cordes d’ivoire | Moine | Arme | 175 | Légendaire | +61 CONC, +125 INT |
| 913 | p20-049 | Bâton de la Braise fendue | Sorcier | Arme | 200 | Légendaire | +149 INT, +64 CONC |
| 914 | p20-050 | Bâton du Soleil captif | Sorcier | Arme | 200 | Légendaire | +115 INT, +98 CONC |
| 915 | p21-001 | Dague du Fer droit | Archer | Arme | 5 | Commun | +2 DEX, +1 FOR |
| 916 | p21-002 | Dague du Bois effilé | Archer | Arme | 5 | Commun | +2 DEX, +1 FOR |
| 917 | p21-003 | Dague du Fil bleui | Archer | Arme | 10 | Commun | +3 DEX, +2 FOR |
| 918 | p21-004 | Dague du Rubis incliné | Archer | Arme | 20 | Commun | +6 DEX, +4 FOR |
| 919 | p21-005 | Dague du Prisme sombre | Archer | Arme | 30 | Peu commun | +11 DEX, +4 FOR, +4 CHA |
| 920 | p21-006 | Dague de la Courbe grise | Archer | Arme | 20 | Commun | +6 DEX, +4 FOR |
| 921 | p21-007 | Dague du Reflet de jade | Archer | Arme | 30 | Peu commun | +11 DEX, +5 FOR, +3 CHA |
| 922 | p21-008 | Dague du Croissant violet | Archer | Arme | 50 | Rare | +24 DEX, +14 FOR |
| 923 | p21-009 | Dague du Dos d’ivoire | Archer | Arme | 20 | Commun | +5 DEX, +3 FOR, +2 CHA |
| 924 | p21-010 | Dague du Crochet solaire | Archer | Arme | 50 | Rare | +26 DEX, +12 FOR |
| 925 | p21-011 | Dague du Talon courbe | Archer | Arme | 30 | Peu commun | +11 DEX, +5 FOR, +3 CHA |
| 926 | p21-012 | Dague du Bec d’or | Archer | Arme | 50 | Rare | +23 DEX, +15 FOR |
| 927 | p21-013 | Dague des Deux crocs rouges | Archer | Arme | 75 | Rare | +32 DEX, +24 FOR |
| 928 | p21-014 | Dague des Ailes claires | Archer | Arme | 50 | Rare | +21 DEX, +10 FOR, +7 CHA |
| 929 | p21-015 | Dague des Entailles bleues | Archer | Arme | 75 | Rare | +30 DEX, +16 FOR, +10 CHA |
| 930 | p21-016 | Dague du Nœud vert | Archer | Arme | 50 | Rare | +22 DEX, +16 FOR |
| 931 | p21-017 | Dague du Tranchant écarlate | Archer | Arme | 75 | Rare | +31 DEX, +25 FOR |
| 932 | p21-018 | Dague du Creux d’argent | Archer | Arme | 75 | Rare | +35 DEX, +21 FOR |
| 933 | p21-019 | Dague de la Garde rubis | Archer | Arme | 100 | Rare | +47 DEX, +28 FOR |
| 934 | p21-020 | Dague de la Flamme jaune | Archer | Arme | 100 | Rare | +49 DEX, +26 FOR |
| 935 | p21-021 | Dague des Ronces de jade | Archer | Arme | 100 | Rare | +43 DEX, +19 FOR, +13 CHA |
| 936 | p21-022 | Dague des Plumes azurées | Archer | Arme | 125 | Épique | +74 DEX, +35 FOR |
| 937 | p21-023 | Dague de la Lame dentelée | Archer | Arme | 75 | Rare | +38 DEX, +18 FOR |
| 938 | p21-024 | Dague du Fil spiralé | Archer | Arme | 125 | Épique | +61 DEX, +48 FOR |
| 939 | p21-025 | Dague de la Corne claire | Archer | Arme | 100 | Rare | +42 DEX, +33 FOR |
| 940 | p21-026 | Dague des Liens de cuir | Archer | Arme | 30 | Peu commun | +12 DEX, +7 FOR |
| 941 | p21-027 | Dague des Gravures solaires | Archer | Arme | 125 | Épique | +69 DEX, +40 FOR |
| 942 | p21-028 | Dague du Verre turquoise | Archer | Arme | 150 | Épique | +86 DEX, +45 FOR |
| 943 | p21-029 | Dague de la Garde carrée | Archer | Arme | 50 | Rare | +25 DEX, +13 FOR |
| 944 | p21-030 | Dague des Dents grises | Archer | Arme | 100 | Rare | +43 DEX, +32 FOR |
| 945 | p21-031 | Dague du Pommeau creux | Archer | Arme | 75 | Rare | +34 DEX, +22 FOR |
| 946 | p21-032 | Dague du Triangle de cuivre | Archer | Arme | 75 | Rare | +33 DEX, +23 FOR |
| 947 | p21-033 | Dague des Deux branches | Archer | Arme | 100 | Rare | +40 DEX, +22 FOR, +13 CHA |
| 948 | p21-034 | Dague du Fil de lune | Archer | Arme | 125 | Épique | +62 DEX, +47 FOR |
| 949 | p21-035 | Dague de l’Os tranchant | Archer | Arme | 100 | Rare | +40 DEX, +35 FOR |
| 950 | p21-036 | Dague des Vagues froides | Archer | Arme | 150 | Épique | +77 DEX, +54 FOR |
| 951 | p21-037 | Dague de la Pointe fauve | Archer | Arme | 125 | Épique | +59 DEX, +50 FOR |
| 952 | p21-038 | Dague du Talon turquoise | Archer | Arme | 150 | Épique | +79 DEX, +52 FOR |
| 953 | p21-039 | Dague de la Courbe des marées | Archer | Arme | 150 | Épique | +80 DEX, +51 FOR |
| 954 | p21-040 | Dague de la Vertèbre ardente | Archer | Arme | 175 | Légendaire | +117 DEX, +69 FOR |
| 955 | p21-041 | Dague des Éclats verts | Archer | Arme | 150 | Épique | +73 DEX, +34 FOR, +24 CHA |
| 956 | p21-042 | Dague des Spirales nocturnes | Sorcier | Arme | 175 | Légendaire | +91 INT, +61 CONC, +34 CHA |
| 957 | p21-043 | Dague de la Flamme rituelle | Sorcier | Arme | 175 | Légendaire | +128 INT, +58 CONC |
| 958 | p21-044 | Dague des Pointes glacées | Archer | Arme | 175 | Légendaire | +126 DEX, +60 FOR |
| 959 | p21-045 | Dague du Tranchant moucheté | Archer | Arme | 150 | Épique | +76 DEX, +55 FOR |
| 960 | p21-046 | Dague des Plumes pourpres | Archer | Arme | 175 | Légendaire | +110 DEX, +76 FOR |
| 961 | p21-047 | Dague des Crocs violets | Archer | Arme | 200 | Légendaire | +138 DEX, +75 FOR |
| 962 | p21-048 | Dague de la Clé solaire | Archer | Arme | 175 | Légendaire | +123 DEX, +63 FOR |
| 963 | p21-049 | Dague des Griffes claires | Archer | Arme | 200 | Légendaire | +141 DEX, +72 FOR |
| 964 | p21-050 | Dague du Creux émeraude | Archer | Arme | 200 | Légendaire | +126 DEX, +87 FOR |
| 965 | p22-001 | Capuche des Nervures d’or | Archer | Tête | 50 | Rare | +8 DEX, +3 FOR, +4 CONST, +20 ARM |
| 966 | p22-002 | Veste des Nervures d’or | Archer | Corps | 50 | Rare | +10 DEX, +12 FOR, +8 CONST, +57 ARM |
| 967 | p22-003 | Gants des Nervures d’or | Archer | Main secondaire | 50 | Rare | +6 DEX, +5 FOR, +4 CONST, +23 ARM |
| 968 | p22-004 | Pantalon des Nervures d’or | Archer | Jambes | 50 | Rare | +12 DEX, +5 FOR, +5 CONST, +28 ARM |
| 969 | p22-005 | Bottes des Nervures d’or | Archer | Pieds | 50 | Rare | +8 DEX, +3 FOR, +4 CONST, +18 ARM |
| 970 | p22-006 | Casque de la Spirale sylvestre | Guerrier | Tête | 125 | Épique | +14 FOR, +7 DEX, +23 CONST, +72 ARM |
| 971 | p22-007 | Cuirasse de la Spirale sylvestre | Guerrier | Corps | 125 | Épique | +23 FOR, +18 DEX, +46 CONST, +201 ARM |
| 972 | p22-008 | Gantelets de la Spirale sylvestre | Guerrier | Main secondaire | 125 | Épique | +14 FOR, +7 DEX, +23 CONST, +82 ARM |
| 973 | p22-009 | Grèves de la Spirale sylvestre | Guerrier | Jambes | 125 | Épique | +18 FOR, +13 DEX, +34 CONST, +98 ARM |
| 974 | p22-010 | Solerets de la Spirale sylvestre | Guerrier | Pieds | 125 | Épique | +23 FOR, +10 DEX, +11 CONST, +62 ARM |

## Visuels réutilisés

Ces objets conservent leurs noms, niveaux, prix et statistiques historiques. Les valeurs de conception proposées dans le manifeste ne leur sont pas appliquées.

| Source | IDs existants conservés |
| --- | --- |
| p01-017 | 86 |
| p01-029 | 91 |
| p03-001 | 2 |
| p08-003 | 3, 72 |
| p08-009 | 77 |
| p08-037 | 82 |
| p08-039 | 87 |
| p11-003 | 79 |
| p11-009 | 84 |
| p11-010 | 1, 74 |
| p11-012 | 89 |
| p11-096 | 8 |
| p11-107 | 7, 76 |
| p12-022 | 81 |
| p16-010 | 88 |
| p16-011 | 83 |
| p16-013 | 4, 73 |
| p16-048 | 78 |
| p18-001 | 13 |
| p18-002 | 14 |
| p18-003 | 15, 90 |
| p18-004 | 16 |
| p18-005 | 17, 75 |
| p18-006 | 5, 18 |
| p18-007 | 19 |
| p18-008 | 20 |
| p18-009 | 21 |
| p18-011 | 22 |
| p18-015 | 85 |
| p18-025 | 80 |
| p20-002 | 26 |
| p20-003 | 25 |

## Reproduction et contrôles

Le manifeste [equipement-001.json](../seeds/lots/equipement-001.json) conserve les noms des archives, leurs empreintes, les chemins source, les doublons, les fichiers installés, les attributions, bonus et IDs. Les images sont conservées octet pour octet.

La base est partagée via `seeds/content-seed.sql` ; les images vivent dans le sous-module frontend. Sur une autre machine, récupérer aussi ce sous-module puis utiliser `scripts/content-load.sh`. Le manifeste est une trace d’import, pas un substitut au seed.

Pour rejouer sur la même base sauvegardée, copier le manifeste dans `/tmp/equipement-001.json` du conteneur `symfony-backend`, puis envoyer `scripts/install-equipement-packs.php` à `php` via stdin. Sans `--apply`, il contrôle seulement le plan ; avec `--apply`, il écrit en transaction et refuse les objets divergents. Les IDs historiques sont vérifiés par nom et ne sont pas recréés. Toujours terminer par `scripts/content-dump.sh`.

Vérifications : second import à zéro création et zéro modification ; 924 références d’images présentes ; 915 SHA-256 conformes ; aucun des six anciens fichiers encore référencé ; budgets et constitution des 883 nouveaux équipements conformes. Le vérificateur local est `scripts/verify-equipement-packs.py`.
