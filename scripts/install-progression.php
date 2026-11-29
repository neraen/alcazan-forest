<?php
/** Contenu de départ : succès, reliques, souvenirs, chantiers et bons de guilde, banquier.
 * docs/PROGRESSION_ECONOMIE_GUILDES_PLAN.md — exécution dans symfony-backend :
 *   docker exec -i symfony-backend php -- --apply < scripts/install-progression.php
 * Sans --apply : validation transactionnelle puis ROLLBACK. Aucun compte joueur modifié.
 * Rejouable : tout est retrouvé par code ou par nom. Sauvegarder avant --apply, puis content-dump.sh.
 *
 * Aucun id de contenu en dur : monstres, quêtes, objets et métiers sont cherchés par leur NOM.
 */
declare(strict_types=1);
$base = getenv('PROGRESSION_BASE') ?: 'chusei';
$db = new PDO("mysql:host=mysql;dbname=$base;charset=utf8mb4", 'root', 'password', [PDO::ATTR_ERRMODE => PDO::ERRMODE_EXCEPTION, PDO::ATTR_DEFAULT_FETCH_MODE => PDO::FETCH_ASSOC]);

function lignes(string $sql, array $p = []): array { global $db; $s = $db->prepare($sql); $s->execute($p); return $s->fetchAll(); }
function faire(string $sql, array $p = []): void { global $db; $s = $db->prepare($sql); $s->execute($p); }
function poser(string $table, array $cle, array $champs): int
{
    global $db;
    $ou = implode(' AND ', array_map(fn ($k) => "`$k` <=> ?", array_keys($cle)));
    $trouve = lignes("SELECT id FROM `$table` WHERE $ou", array_values($cle));
    if (count($trouve) > 1) throw new RuntimeException("Clé ambiguë $table " . json_encode($cle));
    if ($trouve) {
        $id = (int) $trouve[0]['id'];
        if ($champs) faire("UPDATE `$table` SET " . implode(', ', array_map(fn ($k) => "`$k` = ?", array_keys($champs))) . ' WHERE id = ?', [...array_values($champs), $id]);
        return $id;
    }
    $tout = $cle + $champs;
    faire("INSERT INTO `$table` (`" . implode('`, `', array_keys($tout)) . '`) VALUES (' . implode(', ', array_fill(0, count($tout), '?')) . ')', array_values($tout));
    return (int) $db->lastInsertId();
}
function id(string $table, string $nom, string $colonne = 'name'): int
{
    $l = lignes("SELECT id FROM `$table` WHERE `$colonne` = ? ORDER BY id", [$nom]);
    return $l ? (int) $l[0]['id'] : throw new RuntimeException("Introuvable : $table « $nom »");
}
function json(mixed $v): string { return json_encode($v, JSON_THROW_ON_ERROR | JSON_UNESCAPED_UNICODE); }
function titre(string $code, string $texte): string { poser('cosmetique', ['code' => $code], ['type' => 'titre', 'nom' => $texte, 'valeur' => $texte]); return $code; }
function tenue(string $code, string $nom, string $suffixe): string { poser('cosmetique', ['code' => $code], ['type' => 'tenue', 'nom' => $nom, 'valeur' => $suffixe]); return $code; }
function recompense(int $or = 0, array $cosmetiques = [], array $items = []): array
{
    return ['or' => $or, 'items' => $items, 'cosmetiques' => array_map(fn ($c) => ['code' => $c, 'nom' => lignes('SELECT nom FROM cosmetique WHERE code = ?', [$c])[0]['nom']], $cosmetiques)];
}
function consommable(string $nom, int $quantite): array
{
    $c = lignes('SELECT id, nom, icone FROM consommable WHERE nom = ?', [$nom])[0] ?? throw new RuntimeException("Consommable « $nom »");
    return ['type' => 'consommable', 'id' => (int) $c['id'], 'quantite' => $quantite, 'nom' => $c['nom'], 'icone' => $c['icone'], 'position' => null];
}
/** @param array<string, array> $paliers code => [seuil, points, récompense, nom] */
function succes(string $code, string $famille, string $nom, string $description, array $parametres, array $paliers, string $condition = 'mesure', string $statut = 'publie', int $ordre = 0, string $icone = '', bool $secret = false, ?string $indice = null): void
{
    $id = poser('succes_definition', ['code' => $code], [
        'famille' => $famille, 'nom' => $nom, 'description' => $description, 'icone' => $icone, 'type_condition' => $condition, 'parametres' => json($parametres),
        'secret' => $secret ? 1 : 0, 'indice' => $indice, 'ordre' => $ordre,
    ] + (lignes('SELECT 1 FROM succes_definition WHERE code = ?', [$code]) ? [] : ['statut' => $statut, 'version' => 1, 'campagne' => 1]));
    foreach ($paliers as $cle => [$seuil, $points, $recompense, $nomPalier]) {
        poser('succes_palier', ['code' => $code . '_' . $cle], ['definition_id' => $id, 'nom' => $nomPalier, 'seuil' => $seuil, 'points' => $points, 'recompense' => json($recompense)]);
    }
}

$db->beginTransaction();
try {
    /* ------------------------------------------------------------- cosmétiques */
    $t = [
        'chemins' => titre('titre_succes_chemins', 'Enfant des chemins'),
        'ancien' => titre('titre_succes_ancien', 'Ancien de la forêt'),
        'veilleur' => titre('titre_succes_veilleur', 'Veilleur des sentes'),
        'fleau' => titre('titre_succes_fleau', 'Fléau des fourrés'),
        'chasseur' => titre('titre_succes_chasseur', 'Pas feutrés'),
        'geants' => titre('titre_succes_geants', 'Tombeur de géants'),
        'lame' => titre('titre_succes_lame', 'Lame reconnue'),
        'souvient' => titre('titre_succes_souvient', 'La forêt se souvient'),
        'fortune' => titre('titre_succes_fortune', 'Fortune des chemins'),
        'cueilleur' => titre('titre_succes_cueilleur', 'Mains vertes'),
        'maitre' => titre('titre_succes_maitre', 'Main de maître'),
        'compagnon' => titre('titre_succes_compagnon', 'Compagnon bâtisseur'),
        'collection' => titre('titre_succes_collection', 'Gardien des merveilles'),
        'halte' => titre('titre_guilde_halte', 'Bâtisseur de la Halte'),
        'forge' => titre('titre_guilde_forge', 'Feu de la Forge'),
        'jardin' => titre('titre_guilde_jardin', 'Main du Jardin'),
        'cartes' => titre('titre_guilde_cartes', 'Œil des Cartes'),
        'galerie' => titre('titre_guilde_galerie', 'Voix de la Galerie'),
        'lueurs' => titre('titre_chasse_lueurs', 'Veilleur des lueurs'),
        'futaies' => titre('titre_chasse_futaies', 'Ami de l’écorce'),
        'saison' => titre('titre_relique_saison', 'Roi sans saison'),
    ];
    $aube = tenue('tenue_aube', 'Tenue de l’Aube', 'aube');
    $ecorce = tenue('tenue_ecorce', 'Tenue d’écorce ancienne', 'ecorce');

    /* ----------------------------------------------------------------- succès */
    $potion = 'Potion de vie mineure';
    succes('niveau', 'niveau', 'Grandir sous les arbres', 'Atteindre des niveaux de personnage.', ['mesure' => 'niveau'], [
        '5' => [5, 5, recompense(0, [], [consommable($potion, 2)]), 'Premières feuilles'], '10' => [10, 10, recompense(100), 'Jeune pousse'], '20' => [20, 20, recompense(0, [$t['veilleur']]), 'Tronc droit'],
        '30' => [30, 35, recompense(250), 'Haute branche'], '50' => [50, 50, recompense(0, [$t['ancien']]), 'Ancien de la forêt'],
    ], ordre: 10, icone: '/img/icons/shild.png');
    succes('niveau_haut', 'niveau', 'Par-delà la canopée', 'Atteindre les plus hauts niveaux.', ['mesure' => 'niveau'], [
        '75' => [75, 50, recompense(500), null], '100' => [100, 50, recompense(750), null], '125' => [125, 50, recompense(1000), null], '150' => [150, 50, recompense(1500), null], '200' => [200, 50, recompense(2500), null],
    ], statut: 'brouillon', ordre: 11, icone: '/img/icons/shild.png');
    succes('monstres', 'monstres', 'Les fourrés s’éclaircissent', 'Vaincre des monstres, partout dans le monde.', ['mesure' => 'monstres'], [
        '10' => [10, 5, recompense(10), 'Premier sang'], '50' => [50, 5, recompense(25), 'La main se fait'], '100' => [100, 10, recompense(50), 'Cent bêtes'],
        '500' => [500, 20, recompense(0, [$t['chasseur']]), 'Pas feutrés'], '1000' => [1000, 35, recompense(250), 'Mille bêtes'], '5000' => [5000, 50, recompense(0, [$t['fleau']]), 'Fléau des fourrés'],
    ], ordre: 20, icone: '/img/menu/epee.png');
    succes('monstres_haut', 'monstres', 'Légende des fourrés', 'Vaincre des monstres sans nombre.', ['mesure' => 'monstres'], [
        '10000' => [10000, 50, recompense(1000), null], '50000' => [50000, 50, recompense(5000), null],
    ], statut: 'brouillon', ordre: 21, icone: '/img/menu/epee.png');
    succes('boss', 'boss', 'Plus grand que soi', 'Achever des boss.', ['mesure' => 'boss'], [
        '1' => [1, 10, recompense(50), 'Le premier géant'], '5' => [5, 20, recompense(150), 'Cinq géants'], '20' => [20, 35, recompense(0, [$t['geants']]), 'Tombeur de géants'],
    ], ordre: 30, icone: '/img/icons/crown.svg');
    succes('boss_haut', 'boss', 'Salle des trophées', 'Achever des boss, encore.', ['mesure' => 'boss'], [
        '50' => [50, 35, recompense(250), null], '100' => [100, 50, recompense(500), null], '500' => [500, 50, recompense(1000), null],
    ], statut: 'brouillon', ordre: 31, icone: '/img/icons/crown.svg');
    succes('pvp', 'pvp', 'Franc duel', 'Gagner des duels à votre mesure, contre des adversaires différents.', ['mesure' => 'pvp'], [
        '1' => [1, 5, recompense(), 'Première passe'], '10' => [10, 20, recompense(), 'Bretteur'], '25' => [25, 35, recompense(0, [$t['lame']]), 'Lame reconnue'],
    ], ordre: 40, icone: '/img/menu/epee.png');
    succes('pvp_haut', 'pvp', 'Renom des lames', 'Gagner des duels, longtemps.', ['mesure' => 'pvp'], [
        '100' => [100, 50, recompense(), null], '250' => [250, 50, recompense(), null], '1000' => [1000, 50, recompense(), null],
    ], statut: 'brouillon', ordre: 41, icone: '/img/menu/epee.png');
    succes('quetes', 'quetes', 'Ce qu’on raconte', 'Mener des quêtes différentes à leur terme.', ['mesure' => 'quetes'], [
        '1' => [1, 5, recompense(15), 'Une première parole tenue'], '5' => [5, 20, recompense(0, [$t['souvient']]), 'La forêt se souvient'],
    ], ordre: 50, icone: '/img/icons/parchemin.png');
    succes('quetes_haut', 'quetes', 'Mémoire des chemins', 'Mener beaucoup de quêtes à leur terme.', ['mesure' => 'quetes'], [
        '10' => [10, 20, recompense(100), null], '25' => [25, 35, recompense(250), null], '50' => [50, 50, recompense(500), null], '100' => [100, 50, recompense(1000), null],
    ], statut: 'brouillon', ordre: 51, icone: '/img/icons/parchemin.png');
    succes('or_aventure', 'or', 'Ce que rapporte la route', 'Gagner de l’or en quête, dans les coffres et sur le butin.', ['mesure' => 'or_aventure'], [
        '100' => [100, 5, recompense(), 'Les premières pièces'], '1000' => [1000, 20, recompense(), 'Une bourse qui pèse'], '10000' => [10000, 35, recompense(0, [$t['fortune']]), 'Fortune des chemins'],
    ], ordre: 60, icone: '/img/gui/Money03.png');
    succes('or_aventure_haut', 'or', 'L’or des anciens', 'Gagner beaucoup d’or en aventure.', ['mesure' => 'or_aventure'], [
        '100000' => [100000, 50, recompense(), null], '1000000' => [1000000, 50, recompense(), null],
    ], statut: 'brouillon', ordre: 61, icone: '/img/gui/Money03.png');
    succes('recolte', 'recolte', 'Ce que la forêt donne', 'Récolter des ressources.', ['mesure' => 'recolte'], [
        '25' => [25, 5, recompense(10), 'Panier d’écorce'], '100' => [100, 10, recompense(50), 'Gros panier'], '500' => [500, 20, recompense(0, [$t['cueilleur']]), 'Mains vertes'],
    ], ordre: 70, icone: '/img/menu/buches.png');
    foreach (['Herboriste' => 'herboriste', 'Mineur' => 'mineur', 'Bûcheron' => 'bucheron'] as $metier => $cle) {
        succes("recolte_$cle", 'recolte', "Le métier : $metier", "Récolter des ressources de $metier.", ['mesure' => 'recolte', 'metier' => id('metier', $metier, 'nom')], [
            '50' => [50, 10, recompense(25), null],
        ], ordre: 71, icone: '/img/menu/buches.png');
    }
    succes('fabrication', 'fabrication', 'De ses mains', 'Retirer des fabrications terminées de l’établi.', ['mesure' => 'fabrication'], [
        '1' => [1, 5, recompense(10), 'Premier ouvrage'], '10' => [10, 10, recompense(50), 'Dix ouvrages'], '50' => [50, 20, recompense(0, [$t['maitre']]), 'Main de maître'],
    ], ordre: 80, icone: '/img/icons/bag.png');
    succes('guilde', 'guilde', 'Une pierre après l’autre', 'Achever des bons de service pour une guilde.', ['mesure' => 'bons_guilde'], [
        '1' => [1, 5, recompense(), 'Coup de main'], '10' => [10, 20, recompense(0, [$t['compagnon']]), 'Compagnon bâtisseur'],
    ], ordre: 90, icone: '/img/icons/flag.png');
    succes('souvenirs', 'collection', 'Souvenirs de chasse', 'Rapporter des souvenirs de vos chasses.', ['mesure' => 'souvenirs'], [
        '1' => [1, 5, recompense(), 'Un premier souvenir'], '25' => [25, 10, recompense(50), 'Une étagère pleine'],
    ], ordre: 100, icone: '/img/icons/book.png');
    succes('merveilles', 'collection', 'Trois merveilles', 'Posséder la tenue de l’Aube, la tenue d’écorce et le titre du roi sans saison.', ['mesure' => 'cosmetiques', 'codes' => [$aube, $ecorce, $t['saison']]], [
        '3' => [3, 50, recompense(0, [$t['collection']]), 'Gardien des merveilles'],
    ], ordre: 101, icone: '/img/icons/crown.svg');
    succes('deja_vu', 'collection', 'Une lueur dans la poche', 'Découvrir une relique et choisir de la consommer.', ['mesure' => 'cosmetiques', 'codes' => [$aube, $ecorce, $t['saison']]], [
        '1' => [1, 20, recompense(100), 'Une lueur dans la poche'],
    ], ordre: 102, icone: '/img/icons/crown.svg', secret: true, indice: 'Certaines créatures gardent quelque chose de plus précieux que leur peau.');

    $parcours = array_map(fn ($nom) => id('quete', $nom), ['La sève noire', 'Les graines prennent la route', 'Des racines et Dezelle']);
    succes('chapitre_limuren', 'chapitre', 'Les premiers pas de Limuren', 'Du réveil sous les champignons à la table de Dezelle : apprendre les gestes du monde.', ['conditions' => [
        ['mesure' => 'niveau', 'seuil' => 5, 'libelle' => 'Atteindre le niveau 5'],
        ['mesure' => 'quetes', 'cibles' => $parcours, 'seuil' => count($parcours), 'libelle' => 'Suivre la piste de la sève jusqu’à Dezelle'],
        ['mesure' => 'recolte', 'seuil' => 20, 'libelle' => 'Récolter 20 ressources'],
        ['mesure' => 'fabrication', 'seuil' => 1, 'libelle' => 'Retirer une fabrication'],
    ]], ['fin' => [4, 35, recompense(0, [$t['chemins']], [consommable($potion, 5)]), 'Enfant des chemins']], condition: 'ensemble', ordre: 1, icone: '/img/icons/map.png');

    /* --------------------------------------------------------------- reliques */
    $objet = fn (string $nom, string $texte, string $image, int $prix) => poser('objet', ['name' => $nom], ['description' => $texte, 'image' => $image, 'prix_vente' => $prix, 'niveau_ressource' => 0]);
    $relique = function (string $code, string $nom, string $categorie, string $histoire, int $objetId, int $num, int $den, string $cosmetique, array $sources): void {
        $neuf = !lignes('SELECT 1 FROM butin_exceptionnel_definition WHERE code = ?', [$code]);
        $id = poser('butin_exceptionnel_definition', ['code' => $code], [
            'nom' => $nom, 'categorie' => $categorie, 'histoire' => $histoire, 'objet_id' => $objetId, 'quantite' => 1, 'cosmetique_code' => $cosmetique,
        ] + ($neuf ? ['numerateur' => $num, 'denominateur' => $den, 'statut' => 'publie'] : []));
        foreach ($sources as [$table, $cible, $chemin]) {
            poser('butin_exceptionnel_source', ['definition_id' => $id, $table . '_id' => $cible], ['chemin' => $chemin]);
        }
    };
    $relique('larme_aube', 'Larme de l’Aube', 'relique', 'On dit que la première lumière du monde a pleuré en découvrant les roseaux. Les libellules s’en disputent encore les éclats.',
        $objet('Larme de l’Aube', 'Une goutte de lumière qui ne sèche pas. La consommer depuis le livre des reliques révèle la Tenue de l’Aube ; la garder, c’est pouvoir l’échanger.', 'relique-larme-aube.png', 0), 1, 2000, $aube,
        array_map(fn ($n) => ['monstre', id('monstre', $n), 'mort'], ['Libellule', 'Libellule des roseaux', 'Libellule porte-sève']));
    $relique('coeur_ecorce', 'Cœur de l’écorce ancienne', 'relique', 'Sous le chapeau des plus vieux gardiens bat un morceau de bois qui n’a jamais cessé de pousser.',
        $objet('Cœur de l’écorce ancienne', 'Il bat, très lentement. Le consommer depuis le livre des reliques révèle la Tenue d’écorce ancienne.', 'relique-coeur-ecorce.png', 0), 1, 2000, $ecorce,
        array_map(fn ($n) => ['monstre', id('monstre', $n), 'mort'], ['Psilofrost', 'Psilofrost suintant', 'Jeune psilofrost', 'Mycéliandre des clairières', 'Mycotaure des sous-bois', 'Sylvain des ruches']));
    // Boss : UN tirage, au COFFRE. Chemin vérifié (`QuestEffectRegistry::recompenseBoss`).
    $relique('couronne_saison', 'Couronne du roi sans saison', 'trophee', 'Quatre pierres pour quatre saisons, et une pointe noire pour celle qui n’existe pas.',
        $objet('Couronne du roi sans saison', 'Froide d’un côté, tiède de l’autre. La consommer depuis le livre des reliques donne le titre « Roi sans saison ».', 'relique-couronne-saison.png', 0), 1, 100, $t['saison'],
        [['boss', id('boss', 'Grimbald l\'assoiffé'), 'coffre']]);

    $collection = function (string $code, string $nom, string $texte, string $cosmetique, array $monstres, int $ordre): void {
        $neuf = !lignes('SELECT 1 FROM collection_chasse WHERE code = ?', [$code]);
        $id = poser('collection_chasse', ['code' => $code], ['nom' => $nom, 'description' => $texte, 'cosmetique_code' => $cosmetique, 'ordre' => $ordre]
            + ($neuf ? ['kills_par_souvenir' => 10, 'souvenirs_requis' => 100, 'statut' => 'publie'] : []));
        foreach ($monstres as $monstre) {
            poser('collection_chasse_source', ['collection_id' => $id, 'monstre_id' => id('monstre', $monstre)], []);
        }
    };
    $collection('lueurs', 'Lueurs des roseaux', 'Chaque dizaine de libellules laisse un éclat d’aile. Cent éclats racontent une vie au bord de l’eau.', $t['lueurs'], ['Libellule', 'Libellule des roseaux', 'Libellule porte-sève'], 1);
    $collection('futaies', 'Mémoire des futaies', 'Chaque dizaine de gardiens du sous-bois laisse une spore endormie. Cent spores et la forêt vous reconnaît.', $t['futaies'], ['Psilofrost', 'Psilofrost suintant', 'Jeune psilofrost', 'Mycéliandre des clairières', 'Mycotaure des sous-bois', 'Sylvain des ruches'], 2);

    /* --------------------------------------------------------------- chantiers */
    $chantier = function (string $code, string $nom, string $texte, string $visuel, ?string $prerequis, array $recompense, string $decor, int $ordre, array $etapes): void {
        $neuf = !lignes('SELECT 1 FROM guilde_projet_definition WHERE code = ?', [$code]);
        $id = poser('guilde_projet_definition', ['code' => $code], [
            'nom' => $nom, 'description' => $texte, 'visuel' => $visuel, 'prerequis_code' => $prerequis, 'recompense' => json($recompense), 'decor' => $decor, 'ordre' => $ordre,
        ] + ($neuf ? ['statut' => 'publie', 'contribution_min' => 1, 'version' => 1] : []));
        foreach ($etapes as $i => [$nomEtape, $texteEtape, $image, $resultat, $besoins]) {
            $etape = poser('guilde_projet_etape', ['definition_id' => $id, 'position' => $i + 1], ['nom' => $nomEtape, 'description' => $texteEtape, 'visuel' => $image, 'resultat' => $resultat]);
            foreach ($besoins as [$codeBesoin, $type, $objetNom, $libelle, $quantite]) {
                poser('guilde_projet_besoin', ['etape_id' => $etape, 'code' => $codeBesoin], [
                    'type' => $type, 'item_type' => $objetNom !== null ? 'objet' : null, 'item_id' => $objetNom !== null ? id('objet', $objetNom) : null, 'libelle' => $libelle, 'quantite' => $quantite,
                ]);
            }
        }
    };
    $chantier('halte_racines', 'La Halte des racines', 'Une halle oubliée, avalée par les ronces. Trois paires de mains suffisent à la relever.', 'halte-0', null, recompense(0, [$t['halte']]), 'La halle éclairée', 1, [
        ['Déblayer', 'Dégager les pierres et rendre le sol à la lumière.', 'halte-1', 'La ruine est dégagée : on lit de nouveau le seuil.', [['bons', 'bons', null, 'Bons de service', 15]]],
        ['Charpente', 'Dresser les poteaux et lier la toiture.', 'halte-2', 'La structure se dresse : l’emblème du chantier flotte au faîte.', [['bois', 'item', 'Bois de frêne', 'Bois de frêne', 100], ['fer', 'item', 'Minerai de fer', 'Minerai de fer', 40]]],
        // Le nécessaire se fabrique avec les SEPT métiers d'artisanat : aucun n'est indispensable.
        ['Aménager', 'Équiper la halle de nécessaires fabriqués par ses membres, payer l’huile des lanternes.', 'halte-3', 'La halle s’éclaire. La guilde a un toit.', [['necessaire', 'item', 'Nécessaire de route', 'Nécessaire de route', 30], ['or', 'or', null, 'Pièces d’or', 1000]]],
    ]);
    $chantier('forge_guilde', 'La forge commune', 'Un foyer, une enclume, et le droit de faire du bruit tard.', 'terrain-0', 'halte_racines', recompense(0, [$t['forge']]), 'Le foyer de la forge', 2, [
        ['Le foyer', 'Monter le four et la cheminée.', 'terrain-1', 'Les murs sortent de terre.', [['bons', 'bons', null, 'Bons de service', 18], ['fer', 'item', 'Minerai de fer', 'Minerai de fer', 60]]],
        ['La première flamme', 'Allumer, et ne plus jamais éteindre.', 'forge-2', 'Le marteau résonne dans la vallée.', [['bois', 'item', 'Bois de frêne', 'Bois de frêne', 120], ['or', 'or', null, 'Pièces d’or', 1500]]],
    ]);
    $chantier('jardin_guilde', 'Le jardin des simples', 'Des allées, des herbes qui soignent, et un banc pour les vieux.', 'terrain-0', 'halte_racines', recompense(0, [$t['jardin']]), 'Les allées fleuries', 3, [
        ['Retourner la terre', 'Bêcher, épierrer, amender.', 'terrain-1', 'Les plates-bandes sont tracées.', [['bons', 'bons', null, 'Bons de service', 18]]],
        ['Semer', 'Planter ce que la forêt a bien voulu donner.', 'jardin-2', 'Le jardin fleurit, même sous la lune.', [['ortie', 'item', 'Ortie', 'Ortie', 120], ['champignon', 'item', 'Chapeau de champignon bleu', 'Chapeau de champignon bleu', 40], ['or', 'or', null, 'Pièces d’or', 800]]],
    ]);
    $chantier('salle_cartes', 'La salle des cartes', 'Une tour pour voir loin et des tables pour se souvenir d’où l’on vient.', 'terrain-0', 'halte_racines', recompense(0, [$t['cartes']]), 'La tour et ses cartes', 4, [
        ['La tour', 'Élever les murs, une pierre chacun.', 'terrain-1', 'La tour dépasse le toit de la halle.', [['bons', 'bons', null, 'Bons de service', 24], ['bois', 'item', 'Bois de frêne', 'Bois de frêne', 80]]],
        ['Les cartes', 'Parchemins, encres et une rose des vents.', 'cartes-2', 'On voit désormais jusqu’à la Courmasse.', [['velin', 'item', 'Ailes de libellule', 'Ailes de libellule (vélin)', 30], ['or', 'or', null, 'Pièces d’or', 1500]]],
    ]);
    $chantier('galerie_trophees', 'La galerie des trophées', 'Pour que les histoires aient un endroit où se tenir.', 'terrain-0', 'halte_racines', recompense(0, [$t['galerie']]), 'Les trophées de la guilde', 5, [
        ['Les socles', 'Tailler et aligner.', 'terrain-1', 'Les socles attendent.', [['bons', 'bons', null, 'Bons de service', 30]]],
        ['Les trophées', 'Cuirs, ors et souvenirs.', 'galerie-2', 'Chaque trophée a son histoire.', [['cuir', 'item', 'Cuir travaillé', 'Cuir travaillé', 20], ['or', 'or', null, 'Pièces d’or', 2000]]],
    ]);

    $bon = function (string $code, string $nom, string $texte, string $compteur, array $cibles, int $seuil, int $niveau, ?string $metier, int $ordre): void {
        $neuf = !lignes('SELECT 1 FROM guilde_bon_definition WHERE code = ?', [$code]);
        poser('guilde_bon_definition', ['code' => $code], [
            'nom' => $nom, 'description' => $texte, 'compteur' => $compteur, 'cibles' => json($cibles), 'effort' => 1, 'niveau_min' => $niveau,
            'metier_id' => $metier !== null ? id('metier', $metier, 'nom') : null, 'ordre' => $ordre,
        ] + ($neuf ? ['seuil' => $seuil, 'statut' => 'publie'] : []));
    };
    $monstres = fn (array $noms) => array_map(fn ($n) => id('monstre', $n), $noms);
    $bon('abords', 'Garder les abords', 'Vaincre 5 monstres, où vous voulez.', 'monstre_tue', [], 5, 0, null, 1);
    $bon('sousbois', 'Calmer le sous-bois', 'Vaincre 3 psilofrosts, petits ou grands.', 'monstre_tue', $monstres(['Psilofrost', 'Psilofrost suintant', 'Jeune psilofrost']), 3, 0, null, 2);
    $bon('roseaux', 'Ouvrir les roseaux', 'Vaincre 3 libellules de la Courmasse.', 'monstre_tue', $monstres(['Libellule', 'Libellule des roseaux', 'Libellule porte-sève']), 3, 4, null, 3);
    $bon('simples', 'Un panier de simples', 'Récolter 5 ressources d’herboriste.', 'ressource_recoltee', array_map(fn ($l) => (int) $l['id'], lignes('SELECT id FROM objet WHERE metier_id = ?', [id('metier', 'Herboriste', 'nom')])), 5, 0, 'Herboriste', 4);
    $bon('fagots', 'Des fagots pour l’hiver', 'Récolter 5 bois.', 'ressource_recoltee', array_map(fn ($l) => (int) $l['id'], lignes('SELECT id FROM objet WHERE metier_id = ?', [id('metier', 'Bûcheron', 'nom')])), 5, 0, 'Bûcheron', 5);
    $bon('filons', 'Le poids des pierres', 'Récolter 5 minerais.', 'ressource_recoltee', array_map(fn ($l) => (int) $l['id'], lignes('SELECT id FROM objet WHERE metier_id = ?', [id('metier', 'Mineur', 'nom')])), 5, 0, 'Mineur', 6);
    $bon('ouvrage', 'Un ouvrage pour les autres', 'Retirer une fabrication de votre établi.', 'objet_fabrique', [], 1, 0, null, 7);

    /* --------------------------------------------------------------- banquier */
    $quete = poser('quete', ['name' => 'Un contrat très bien relu'], [
        'minimal_level' => 10, 'quete_id' => null,
        'introduction' => "Derrière un comptoir deux fois trop grand, un petit homme caresse une pile de pièces et vous observe à travers un monocle.\nMaître Octave Grippe-Sou dirige la Banque des Racines. Il l’a fondée, il la balaie, et il en est le premier client.",
    ]);
    $pnj = poser('pnj', ['name' => 'Maître Octave Grippe-Sou'], ['avatar' => 'octave.png', 'skin' => 'octaveSkin', 'description' => 'Directeur autoproclamé de la Banque des Racines.', 'type' => 'banque', 'quete_id' => $quete]);
    $carte = id('carte', 'Limuren - Armurerie & Auberge', 'nom');
    $case = lignes('SELECT * FROM carte_carreau WHERE carte_id = ? AND abscisse = 21 AND ordonnee = 12', [$carte])[0] ?? throw new RuntimeException('Case du banquier absente');
    if ($case['pnj_id'] !== null && (int) $case['pnj_id'] !== $pnj) throw new RuntimeException('Case du banquier occupée');
    foreach (['interaction_id', 'monstre_carreau_id', 'boss_id', 'action_id'] as $champ) if ($case[$champ] !== null) throw new RuntimeException("Case du banquier occupée ($champ)");
    faire('UPDATE carte_carreau SET pnj_id = ? WHERE id = ?', [$pnj, $case['id']]);

    // Positions libérées d'abord : l'unicité (quête, position) ne tolère pas un échange sur place.
    faire('UPDATE sequence SET position = -id WHERE quete_id = ?', [$quete]);
    $etapes = [
        ['Votre argent dort', "« Votre argent dort ? Scandaleux. Chez moi, il travaille. Principalement pour ma réputation. »\nIl pousse vers vous un contrat plus long que le comptoir, et une plume.\n« Lisez le contrat. Mon enthousiasme n’a aucune valeur contractuelle. »", 'Lire le contrat, vraiment.'],
        ['Les petites lignes', "Vous lisez. Le taux change chaque jour, le même pour tout le monde. Seul compte le plus bas solde de la journée : un dépôt de dernière minute ne rapporte rien le jour même, et un retrait ne se rattrape pas en redéposant.\nAu-delà d’un plafond, l’or est gardé mais ne rapporte plus. Retirer est toujours libre, et gratuit.\n« Une croissance discrète, » souffle Octave. « Les grandes fortunes détestent faire du bruit. »", 'Et si je veux tout reprendre ?'],
        ['La question qui fâche', "Le monocle tombe. Il le rattrape.\n« Retirer ? Maintenant ? Mais vos pièces commenceraient tout juste à s’attacher à moi… »\nUn soupir. « C’est votre or. Quand vous voulez, jusqu’à la dernière pièce. C’est écrit, hélas, et c’est moi qui l’ai écrit. »\nIl vous tend la plume. Votre compte s’ouvrira au comptoir, ou depuis le menu Banque, où que vous soyez.", 'Signer.'],
    ];
    foreach ($etapes as $i => [$nom, $texte, $bouton]) {
        $sequence = poser('sequence', ['quete_id' => $quete, 'name' => $nom], ['pnj_id' => $pnj, 'position' => $i + 1, 'dialogue_titre' => $nom, 'dialogue_contenu' => $texte]);
        $lien = lignes('SELECT a.id FROM action a JOIN sequence_action sa ON sa.action_id = a.id WHERE sa.sequence_id = ?', [$sequence]);
        $champs = ['name' => $bouton, 'action_type' => 11, 'quantity' => 1, 'ends_quest' => 0];
        if ($lien) {
            poser('action', ['id' => $lien[0]['id']], $champs);
        } else {
            faire('INSERT INTO action (name, action_type, quantity, ends_quest) VALUES (?, ?, ?, ?)', array_values($champs));
            poser('sequence_action', ['sequence_id' => $sequence, 'action_id' => (int) $db->lastInsertId()], ['position' => 1]);
        }
    }
    // Le comptoir, une fois la quête faite : la séquence sans quête du PNJ.
    poser('sequence', ['pnj_id' => $pnj, 'quete_id' => null], ['position' => 1, 'name' => 'Comptoir d’Octave', 'dialogue_titre' => 'La Banque des Racines', 'dialogue_contenu' => '« Vous et moi avons beaucoup en commun. Surtout votre argent, si vous signez ici. »']);

    $bilan = [];
    foreach (['succes_definition', 'succes_palier', 'butin_exceptionnel_definition', 'collection_chasse', 'guilde_projet_definition', 'guilde_bon_definition'] as $table) {
        $bilan[] = $table . '=' . lignes("SELECT COUNT(*) n FROM $table")[0]['n'];
    }
    $publies = lignes("SELECT COUNT(*) n FROM succes_palier p JOIN succes_definition d ON d.id = p.definition_id WHERE d.statut = 'publie'")[0]['n'];
    echo implode(' ', $bilan), " paliers publiés=$publies banquier=$pnj quete=$quete\n";

    if (in_array('--apply', $argv, true)) {
        $db->commit();
        echo "Appliqué sur $base.\n";
    } else {
        $db->rollBack();
        echo "Vérifié puis annulé (relancer avec --apply).\n";
    }
} catch (Throwable $erreur) {
    $db->rollBack();
    fwrite(STDERR, get_class($erreur) . ' : ' . $erreur->getMessage() . "\n");
    exit(1);
}
