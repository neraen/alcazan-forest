<?php
/** Import du manifeste equipement-001.json, préparé après inspection visuelle.
 * Copier le manifeste dans /tmp/equipement-001.json du conteneur symfony-backend.
 * docker exec -i symfony-backend php -- [--apply] < scripts/install-equipement-packs.php
 * Sans --apply : lecture et contrôles seulement. Sauvegarder avant application.
 * Après application : ./scripts/content-dump.sh. Aucun inventaire ni butin modifié.
 */
declare(strict_types=1);
$m=json_decode(file_get_contents('/tmp/equipement-001.json'),true,512,JSON_THROW_ON_ERROR);
$db=new PDO('mysql:host=mysql;dbname=chusei;charset=utf8mb4','root','password',[PDO::ATTR_ERRMODE=>PDO::ERRMODE_EXCEPTION,PDO::ATTR_DEFAULT_FETCH_MODE=>PDO::FETCH_ASSOC]);
function query(string $sql,array $p=[]):array {global $db;$q=$db->prepare($sql);$q->execute($p);return $q->columnCount()?$q->fetchAll():[];}
function canonical(array $a):array {ksort($a);return array_map('intval',$a);}
$apply=in_array('--apply',$argv,true);$report=['applied'=>$apply,'created'=>[],'reused'=>[],'changes'=>[]];
$db->beginTransaction();
try {
 $before=query('SELECT * FROM equipement_caracteristique WHERE equipement_id IN ('.implode(',',array_unique(array_merge(array_column($m['remplacements'],'id'),...array_column($m['items'],'existingIds')))).') ORDER BY id');
 foreach($m['remplacements'] as $c){
  $r=query('SELECT * FROM equipement WHERE id=? FOR UPDATE',[$c['id']])[0]??throw new RuntimeException('Équipement absent '.$c['id']);
  if($r['nom']!==$c['nom'] || !in_array($r['icone'],[$c['ancienneIcone'],$c['icone']],true) || !in_array((int)$r['position_equipement_id'],[$c['anciennePosition'],$c['position']],true))throw new RuntimeException('Objet modifié depuis le plan : '.$c['id']);
  if((int)$r['position_equipement_id']!==$c['position'] && query('SELECT id FROM user_equipement WHERE equipement_id=?',[$c['id']]))throw new RuntimeException('Changement de position interdit pour un objet porté');
  if($r['icone']!==$c['icone'] || (int)$r['position_equipement_id']!==$c['position']){
   if($apply)query('UPDATE equipement SET icone=?,position_equipement_id=? WHERE id=?',[$c['icone'],$c['position'],$c['id']]);
   $report['changes'][]=$c['id'];
  }
 }
 foreach($m['items'] as $it){
  if($it['existingIds']){
   foreach($it['existingIds'] as $id){
    $r=query('SELECT id FROM equipement WHERE id=?',[$id]);if(!$r)throw new RuntimeException('Référence absente '.$id);
   }
   $report['reused'][$it['key']]=$it['existingIds'];continue;
  }
  $existing=query('SELECT * FROM equipement WHERE icone=? AND position_equipement_id=? FOR UPDATE',[$it['icone'],$it['position']]);
  if(count($existing)>1)throw new RuntimeException('Icône ambiguë '.$it['key']);
  if($existing){
   $e=$existing[0];$id=(int)$e['id'];
   foreach(['nom'=>'nom','level_min'=>'niveau','rarity_id'=>'rarete','prix_achat'=>'prixAchat','prix_revente'=>'prixRevente','description'=>'description'] as $dbkey=>$key)if((string)$e[$dbkey] !== (string)$it[$key])throw new RuntimeException('Équipement existant divergent '.$it['key'].' '.$dbkey);
   $stats=[];foreach(query('SELECT caracteristique_id,valeur FROM equipement_caracteristique WHERE equipement_id=?',[$id]) as $s)$stats[$s['caracteristique_id']]=$s['valeur'];
   if(canonical($stats)!==canonical($it['caracteristiques']))throw new RuntimeException('Caractéristiques divergentes '.$it['key']);
   $cl=array_map('intval',array_column(query('SELECT classe_id FROM equipement_classe WHERE equipement_id=?',[$id]),'classe_id'));$want=$it['classes'];sort($cl);sort($want);if($cl!==$want)throw new RuntimeException('Classes divergentes '.$it['key']);
   $report['reused'][$it['key']]=[$id];continue;
  }
  if(query('SELECT id FROM equipement WHERE nom=?',[$it['nom']]))throw new RuntimeException('Nom déjà utilisé '.$it['nom']);
  $id=null;
  if($apply){
   query('INSERT INTO equipement (nom,icone,position_equipement_id,rarity_id,level_min,prix_achat,prix_revente,description) VALUES (?,?,?,?,?,?,?,?)',[$it['nom'],$it['icone'],$it['position'],$it['rarete'],$it['niveau'],$it['prixAchat'],$it['prixRevente'],$it['description']]);$id=(int)$db->lastInsertId();
   foreach($it['classes'] as $c)query('INSERT INTO equipement_classe (equipement_id,classe_id) VALUES (?,?)',[$id,$c]);
   foreach($it['caracteristiques'] as $c=>$v)query('INSERT INTO equipement_caracteristique (equipement_id,caracteristique_id,valeur) VALUES (?,?,?)',[$id,$c,$v]);
  }
  $report['created'][$it['key']]=$id;
 }
 $after=query('SELECT * FROM equipement_caracteristique WHERE equipement_id IN ('.implode(',',array_unique(array_merge(array_column($m['remplacements'],'id'),...array_column($m['items'],'existingIds')))).') ORDER BY id');
 if($before!==$after)throw new RuntimeException('Caractéristiques historiques modifiées');
 if($apply)$db->commit();else $db->rollBack();
 echo json_encode($report,JSON_PRETTY_PRINT|JSON_UNESCAPED_UNICODE|JSON_THROW_ON_ERROR)."\n";
} catch(Throwable $e){if($db->inTransaction())$db->rollBack();fwrite(STDERR,$e->getMessage()."\n");exit(1);}
