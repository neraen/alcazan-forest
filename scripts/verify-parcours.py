#!/usr/bin/env python3
"""Essai du contenu installé via API locale, personnages QA ordinaires uniquement.
Ne réinitialise aucune base. Les identifiants des personnages créés restent dans backups/.
Les attaques n'attendent pas le cooldown client : ce contrôle n'est pas un chronométrage humain.
Usage: python3 scripts/verify-parcours.py [archer|guerrier|sorcier|moine]
"""
import collections,json,pathlib,subprocess,sys,time,urllib.request,urllib.error
ROOT=pathlib.Path(__file__).resolve().parents[1]
BASE='http://127.0.0.1:8080/api/'
def sql(query):
    raw=subprocess.check_output(['docker','exec','mysql','mysql','--default-character-set=utf8mb4','-uroot','-ppassword','-N','chusei','-e',query],stderr=subprocess.DEVNULL).decode()
    return [json.loads(l) for l in raw.splitlines() if l]
grid=sql("SELECT JSON_OBJECT('id',id,'map',carte_id,'x',abscisse,'y',ordonnee,'usable',is_usable,'wrap',is_wrap,'target',target_map_id,'targetCase',target_wrap,'pnj',pnj_id,'monster',monstre_carreau_id,'interaction',interaction_id,'player',joueur_id) FROM carte_carreau")
coords={(c['map'],c['x'],c['y']):c for c in grid}
ids={c['id']:c for c in grid}
manifest=json.loads((ROOT/'seeds/lots/parcours-limuren-012.json').read_text())
ysee,maelle,bert,marin=manifest['pnj'];recipes=manifest['recettes']

def request(path,data=None,token=None,allow=False):
    req=urllib.request.Request(BASE+path,json.dumps(data or {}).encode(),{'Content-Type':'application/json',**({'Authorization':'Bearer '+token} if token else {})})
    try:
        with urllib.request.urlopen(req) as r: return json.load(r)
    except urllib.error.HTTPError as e:
        body=e.read().decode()
        if allow:return {'http':e.code,'body':body}
        raise RuntimeError(path+' '+str(e.code)+' '+body[:1200])

class Player:
 def __init__(self,classe):
    self.classe=classe;self.hits=0;self.potions=0;self.steps=0
    tag=str(time.time_ns())[-12:]
    self.credentials={'pseudo':'QA'+classe[:3]+tag,'email':'parcours.'+tag+'@test.alcazan.fr','password':'Parcours-QA-'+tag+'!','sexe':'masculin'}
    self.id=request('users',self.credentials)['id']
    self.token=request('login_check',{'username':self.credentials['email'],'password':self.credentials['password']})['token']
    (ROOT/'backups'/('parcours-qa-'+str(self.id)+'.json')).write_text(json.dumps(self.credentials|{'id':self.id}))
    # Les comptes QA ne doivent pas polluer les classements publics.
    sql('UPDATE user SET hors_classement=1 WHERE id='+str(int(self.id)))
    for c in grid:c['player']=None
    for occupied in sql("SELECT JSON_OBJECT('id',id,'player',joueur_id) FROM carte_carreau WHERE joueur_id IS NOT NULL"):
     ids[occupied['id']]['player']=occupied['player']
    self.refresh();print('Nouveau personnage',self.id,classe,flush=True)
 def post(self,path,data=None,allow=False):return request(path,data,self.token,allow)
 def refresh(self):
    self.state=self.post('joueur/data/minimal');self.pos=(self.state['mapId'],self.state['caseAbscisse'],self.state['caseOrdonnee']);return self.state
 def go(self,map,x,y,adj=False):
    self.refresh();target=(map,x,y);assert self.pos[0]==map,('carte incorrecte',self.pos,target)
    def goal(p):return max(abs(p[1]-x),abs(p[2]-y))<=1 if adj else p==target
    q=collections.deque([self.pos]);prev={self.pos:None};end=None
    while q:
     p=q.popleft()
     if goal(p):end=p;break
     for dx in [-1,0,1]:
      for dy in [-1,0,1]:
       n=(map,p[1]+dx,p[2]+dy);c=coords.get(n)
       if n in prev or not c or not c['usable'] or c['pnj'] or c['wrap'] or (c['player'] and c['player']!=self.id):continue
       prev[n]=p;q.append(n)
    assert end is not None,('Aucun chemin',self.pos,target,adj)
    path=[]
    while prev[end] is not None:path.append(end);end=prev[end]
    for p in reversed(path):
     self.post('joueur/case/update_position',{'mapId':map,'caseAbscisse':p[1],'caseOrdonnee':p[2],'depuisAbscisse':self.pos[1],'depuisOrdonnee':self.pos[2]});self.pos=p;self.steps+=1
    self.refresh()
    assert goal(self.pos),('Déplacement non effectué',self.pos,target)
 def npc(self,id):
    c=next(c for c in grid if c['pnj']==id and c['map']==self.pos[0]);self.go(c['map'],c['x'],c['y'],True)
 def start(self,id):
    self.npc(id);r=self.post('quest/start',{'pnjId':id});assert r['status']=='step',r;return self.depart(r)
 def depart(self,r):
    if r.get('step') and r['step']['dialogue']['title'].startswith('Départ — '):
     st=r['step'];r=self.post('quest/action',{'sequenceId':st['sequenceId'],'actionId':st['actions'][0]['actionId']});assert r.get('closeDialogue') is True,r
    return r
 def action(self,r,index=0,expect='step'):
    st=r['step'];a=st['actions'][index];res=self.post('quest/action',{'sequenceId':st['sequenceId'],'actionId':a['actionId']});assert res['status']==expect,(st['dialogue']['title'],a,res);return self.depart(res) if expect=='step' else res
 def interaction(self,x,y):
    self.go(self.pos[0],x,y,True);return self.post('interaction/executer',{'carteCarreauId':coords[(self.pos[0],x,y)]['id']})
 def cross(self,x,y):
    self.go(self.pos[0],x,y,True);c=coords[(self.pos[0],x,y)];r=self.post('joueur/map/update_position',{'wrapId':c['id'],'targetMapId':c['target'],'targetWrap':c['targetCase']});assert r.get('mapId')==c['target'],r;self.refresh()
 def hunt(self,group,count,spell):
    c=next(c for c in grid if c['monster']==group);self.go(c['map'],c['x'],c['y']);kills=0
    for _ in range(100):
     if self.refresh()['currentLife']<160:
      r=self.post('joueur/use/consommable',{'consommableId':1});assert not r['message'],r;self.potions+=1
     target=self.post('target/monstre',{'targetId':group})
     r=self.post('joueur/attack/monster',{'spellId':spell,'targetId':group});self.hits+=1
     assert all(k in r for k in ['damage','experience','newExperience','level','lifeJoueur','damageReturns','droppedItems','message','pa']),r
     assert r['lifeJoueur']>0,r
     if r['damage']>=target['monstreLife']:kills+=1
     if kills==count:return
    raise RuntimeError('Chasse interminable')
 def run(self):
    q=self.start(1);q=self.action(q)
    self.action(q,expect='blocked');self.hunt(1,3,3);self.npc(1);q=self.action(q)
    ai={'archer':0,'guerrier':1,'sorcier':2,'moine':3}[self.classe];q=self.action(q,ai)
    self.action(q,ai,expect='blocked')
    eq={'archer':2,'guerrier':24,'sorcier':25,'moine':26}[self.classe]
    for piece in manifest['panoplies'][str(ai+1)]:self.post('inventaire/equipement/wear',{'idEquipement':piece})
    q=self.action(q,ai)
    self.post('quest/journal')
    self.interaction(10,11);self.npc(1);q=self.action(q)
    spell={'archer':1,'guerrier':4,'sorcier':7,'moine':6}[self.classe]
    self.hunt(6,2,spell);self.npc(1);q=self.action(q);assert self.refresh()['niveau']>=2
    q=self.action(q);self.action(q,expect='done');print(self.classe,'tutoriel OK',flush=True)
    # Une branche différente par classe, sans oublier de métier.
    m={'archer':1,'guerrier':2,'sorcier':3,'moine':4}[self.classe]
    self.cross(8,0);q=self.start(ysee);self.npc(8);self.post('metier/apprendre',{'metierId':m})
    x,y={1:(5,12),2:(9,8),3:(5,11),4:(7,12)}[m];self.interaction(x,y);self.npc(ysee);q=self.action(q,m-1);self.action(q,expect='done')
    cm={'archer':5,'guerrier':6,'sorcier':7,'moine':8}[self.classe]
    self.npc(8);self.post('metier/apprendre',{'metierId':cm})
    q=self.start(bert);q=self.action(q);self.action(q,expect='done')
    self.cross(9,0)
    silas=manifest['relais']['silas'];orrin=manifest['relais']['orrin']
    q=self.start(silas);self.action(q,expect='blocked')
    self.interaction(8,9);self.npc(silas);q=self.action(q);self.action(q,expect='done')
    locked=self.post('quest/start',{'pnjId':7});assert locked['status']=='locked',locked
    self.cross(9,0);q=self.start(orrin);q=self.action(q);self.action(q,expect='blocked')
    self.go(7,20,5);self.interaction(20,4);self.npc(orrin);q=self.action(q)
    finished=q['step'];self.action(q,expect='done')
    repeated=self.post('quest/action',{'sequenceId':finished['sequenceId'],'actionId':finished['actions'][0]['actionId']},True)
    assert repeated.get('http')==400,repeated
    self.go(7,20,2);self.cross(9,0);self.cross(23,15)
    print(self.classe,'relais Silas/Orrin et pont OK',flush=True)
    q=self.start(7);q=self.action(q);q=self.action(q)
    self.cross(0,14);self.hunt(10,3,spell);self.cross(23,15);self.npc(7);q=self.action(q)
    q=self.action(q,0);q=self.action(q);q=self.action(q,1) # mauvaise piste puis correction
    self.action(q,expect='blocked');self.cross(0,14);self.hunt(9,1,spell);self.cross(23,15);self.npc(7);q=self.action(q)
    q=self.action(q,0 if self.classe in ['archer','moine'] else 1);last=q['step'];self.action(q,expect='done')
    repeated=self.post('quest/action',{'sequenceId':last['sequenceId'],'actionId':last['actions'][0]['actionId']},True);assert repeated.get('http')==400,repeated
    self.post('inventaire/equipement/wear',{'idEquipement':13})
    self.cross(18,12)
    q=self.start(maelle);q=self.action(q)
    self.npc(maelle);self.action(q,cm-5,expect='blocked')
    self.post('craft/lancer',{'recetteId':recipes[str(cm)],'mode':'recyclage'})
    commands=self.post('craft/commandes')['commandes'];command=commands[0];print('Fabrication',cm,'en cours',flush=True)
    self.action(q,cm-5,expect='blocked');time.sleep(21)
    self.post('craft/retirer',{'commandeId':command['id']});q=self.action(q,cm-5);self.action(q,expect='done')
    q=self.start(marin)
    self.npc(3);self.post('joueur/sell/shop',{'type':'objet','id':1,'quantite':1});self.npc(marin);q=self.action(q);q=self.action(q);assert q['closeDialogue'] is True
    if self.refresh()['niveau']<4:self.action(q,expect='blocked')
    # Les provisions ont été reçues avant ce départ. Monter réellement par les combats.
    def vers(dest):
     c=next(c for c in grid if c['map']==self.pos[0] and c['wrap'] and c['target']==dest);self.cross(c['x'],c['y'])
    vers(3);vers(6)
    while self.refresh()['niveau']<4:self.hunt(10,1,spell)
    vers(3);vers(4);self.npc(marin);q=self.action(q);self.action(q,expect='done')
    journal=self.post('quest/journal');assert len(journal['terminees'])==len(manifest['quetes']),journal
    state=self.refresh();report={'classe':self.classe,'joueur':self.id,'pas':self.steps,'attaques':self.hits,'potions_utilisees':self.potions,'niveau':state['niveau'],'pa_restants':state['actionPoint'],'pm_restants':state['mouvementPoint'],'vie_restante':state['currentLife'],'or':state['money'],'quetes_terminees':len(manifest['quetes'])}
    (ROOT/'backups'/('parcours-resultat-'+self.classe+'.json')).write_text(json.dumps(report,indent=2,ensure_ascii=False))
    # Quitter les chemins des autres personnages de test.
    parking=next(c for c in grid if c['map']==4 and c['x'] in [2,3,4] and 10<=c['y']<=14 and c['usable'] and not c['player'] and not c['pnj'] and not c['wrap'])
    self.go(4,parking['x'],parking['y'])
    print(json.dumps(report,ensure_ascii=False),flush=True)

if __name__=='__main__':
 for classe in (sys.argv[1:] or ['archer']):Player(classe).run()
