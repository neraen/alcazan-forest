# Simulation des taux et des découvertes — 25 novembre 2026

Rapport demandé par le lot 0 de `PROGRESSION_ECONOMIE_GUILDES_PLAN.md`. Reproductible :
`app:banque:bareme` (sans `--publier`) et l'écran d'administration Économie / Reliques, tous deux sur
`SimulationProgressionService`, qui rejoue les VRAIES règles (plus bas solde, plafond, fractions).

## Ce qui est mesuré

Base de développement, 25/11/2026, donc un monde d'essai et pas une population de joueurs :

| Mesure | Valeur |
|---|---|
| Comptes | 53 |
| Or détenu par tous les comptes | 276 689 |
| Monstres vaincus enregistrés dans les compteurs | 272 |
| Libellules vaincues sur 7 jours (journal) | 149 |
| Ventes conclues reprises de l'hôtel | 1, entre comptes techniques donc exclue |

Aucune de ces valeurs ne permet de régler un taux ou une chance : trop peu de joueurs, pas de marché.

## Ce qui est supposé : la banque

Barème proposé : 1, 2, 3 ou 5 points de base par jour (poids 30, 40, 25, 5), soit 0,021 % en moyenne,
plafond rémunéré 100 000 or. Le taux moyen est appliqué chaque jour.

| Profil hypothétique | 30 j | 90 j | 365 j |
|---|---:|---:|---:|
| 500 or, immobile | 3 | 9 | 39 |
| 10 000 or, immobile | 60 | 187 | 791 |
| 100 000 or (au plafond) | 600 | 1 860 | 7 620 |
| 1 000 000 or | 600 | 1 860 | 7 620 |
| Apports de 200 or par jour | 17 | 167 | 2 843 |
| 10 000 or retirés et redéposés chaque jour | 0 | 0 | 0 |
| 1 000 000 or sur 10 comptes | 6 000 | 18 600 | 76 200 |

Lecture : le plafond tient par compte, il ne tient pas contre la dispersion. Dix comptes au niveau 10,
chacun avec la quête faite, décuplent le plafond. Rien ne l'empêche techniquement ; l'écran Économie
montre l'émission d'intérêts et la concentration, et alerte à 5 % de l'or créé par le jeu sur 7 jours
(sous 10 000 or de base de comparaison, il n'affiche que les montants absolus).

## Ce qui est supposé : les découvertes

Hypothèse d'activité : 150 monstres éligibles par jour, 3 coffres de boss par jour.

| Occurrences | 1 / 2 000 par monstre |
|---:|---:|
| 500 | 22,1 % |
| 1 000 | 39,4 % |
| 2 000 | 63,2 % |
| 5 990 | 95,0 % |

| Coffres | 1 / 100 par coffre |
|---:|---:|
| 50 | 39,5 % |
| 100 | 63,4 % |
| 300 | 95,1 % |

À 150 monstres par jour, l'attente moyenne est de 13,3 jours par relique ; à 3 coffres, 33,3 jours.
Les souvenirs donnent leur cosmétique à coup sûr après 1 000 monstres de la collection.

## À refaire

Avec de vrais joueurs, reprendre au moins : distribution des fortunes, monstres éligibles par joueur
actif et par jour, part des reliques consommées. Les curseurs (barème, chances, coûts) se règlent sans
toucher au code.
