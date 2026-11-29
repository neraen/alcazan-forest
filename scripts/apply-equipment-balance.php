<?php
/** Read-only by default; --apply applies the guarded v2 plan and refreshes wearers' bonuses.
 * Copy seeds/lots/equipement-001-equilibrage-v2.json to /tmp/equipement-balance.json in the container.
 * docker exec -i symfony-backend php -- [--apply] < scripts/apply-equipment-balance.php
 * Backup first, then content-dump.sh after application. No loot or inventory mutations.
 */
declare(strict_types=1);
require getcwd().'/vendor/autoload.php';
(new Symfony\Component\Dotenv\Dotenv())->bootEnv(getcwd().'/.env');
$kernel=new App\Kernel('dev',true);$kernel->boot();$registry=$kernel->getContainer()->get('doctrine');
$em=$registry->getManager();$db=$em->getConnection();
if($db->fetchOne('SELECT DATABASE()')!=='chusei')throw new RuntimeException('Base inattendue');
$services=[Doctrine\Persistence\ManagerRegistry::class=>$registry,Doctrine\ORM\EntityManagerInterface::class=>$em];
function resolve(string $class):object {global $services;$r=new ReflectionClass($class);return $services[$class]??=$r->newInstanceArgs(array_map(fn($p)=>resolve($p->getType()->getName()),$r->getConstructor()?->getParameters()??[]));}
function canonical(array $a):array {ksort($a);return array_map('intval',$a);}
$plan=json_decode(file_get_contents('/tmp/equipement-balance.json'),true,512,JSON_THROW_ON_ERROR);
$apply=in_array('--apply',$argv,true);$pending=[];$db->beginTransaction();
try{
 foreach($plan['changes'] as $x){
  $e=$db->fetchAssociative('SELECT * FROM equipement WHERE id=? FOR UPDATE',[$x['id']]);
  if(!$e || $e['nom']!==$x['nom'] || $e['icone']!==$x['icone'] || (int)$e['level_min']!==$x['niveau'] || (int)$e['rarity_id']!==$x['rarete'] || (int)$e['position_equipement_id']!==$x['position'])throw new RuntimeException('Fiche divergente '.$x['id']);
  $stats=$db->fetchAllKeyValue('SELECT caracteristique_id,valeur FROM equipement_caracteristique WHERE equipement_id=?',[$x['id']]);
  if(canonical($stats)===canonical($x['apres']) && $e['description']===$x['description'])continue;
  if(canonical($stats)!==canonical($x['avant']) || $e['description']!==$x['descriptionAvant'])throw new RuntimeException('Retouche récente à préserver '.$x['id']);
  if(array_sum($x['avant'])-($x['avant'][7]??0)!==array_sum($x['apres'])-($x['apres'][7]??0) || ($x['avant'][7]??0)!==($x['apres'][7]??0))throw new RuntimeException('Budget divergent '.$x['id']);
  $pending[]=$x;
 }
 $ids=array_column($pending,'id');$users=[];
 if($ids){$users=array_map('intval',$db->fetchFirstColumn('SELECT DISTINCT user_id FROM user_equipement WHERE equipement_id IN ('.implode(',',$ids).') ORDER BY user_id'));}
 if($apply){
  foreach($users as $uid)$db->fetchOne('SELECT id FROM user WHERE id=? FOR UPDATE',[$uid]);
  foreach($pending as $x){
   $old=$db->fetchAllKeyValue('SELECT caracteristique_id,valeur FROM equipement_caracteristique WHERE equipement_id=?',[$x['id']]);
   foreach($x['apres'] as $c=>$v){
    if(isset($old[$c]))$db->executeStatement('UPDATE equipement_caracteristique SET valeur=? WHERE equipement_id=? AND caracteristique_id=?',[$v,$x['id'],$c]);
    else $db->insert('equipement_caracteristique',['equipement_id'=>$x['id'],'caracteristique_id'=>$c,'valeur'=>$v]);
   }
   foreach($old as $c=>$v)if(!isset($x['apres'][$c]))$db->delete('equipement_caracteristique',['equipement_id'=>$x['id'],'caracteristique_id'=>$c]);
   $db->update('equipement',['description'=>$x['description']],['id'=>$x['id']]);
  }
  $em->clear();
  $wear=resolve(App\service\EquipementEquipeService::class);
  foreach($users as $uid){
   $user=$em->find(App\Entity\User::class,$uid);$wear->recalculerBonus($user);
   $expected=$db->fetchAllKeyValue('SELECT ec.caracteristique_id,SUM(ec.valeur) FROM user_equipement ue JOIN equipement_caracteristique ec ON ec.equipement_id=ue.equipement_id WHERE ue.user_id=? GROUP BY ec.caracteristique_id',[$uid]);
   $actual=$db->fetchAllKeyValue('SELECT caracteristique_id,points FROM joueur_caracteristique_bonus WHERE joueur_id=?',[$uid]);
   foreach($actual as $c=>$v)if((int)$v!==(int)($expected[$c]??0))throw new RuntimeException('Bonus incorrect');
   foreach($expected as $c=>$v)if((int)$v!==(int)($actual[$c]??0))throw new RuntimeException('Bonus absent');
  }
  $db->commit();
 }else $db->rollBack();
 echo json_encode(['applied'=>$apply,'items'=>count($pending),'wearers'=>count($users),'statsChanged'=>count(array_filter($pending,fn($x)=>canonical($x['avant'])!==canonical($x['apres'])))],JSON_PRETTY_PRINT)."\n";
}catch(Throwable $e){if($db->isTransactionActive())$db->rollBack();throw $e;}
