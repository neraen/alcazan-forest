#!/usr/bin/env python3
"""Regression checks for the authored balance plan; optional live snapshot JSON argument."""
import collections
import json
from pathlib import Path
import sys
ROOT=Path(__file__).resolve().parents[1]
p=json.loads((ROOT/'seeds/lots/equipement-001-equilibrage-v2.json').read_text())['changes']
assert len(p)==883 and len({x['id'] for x in p})==883
main={'Archer':'3','Guerrier':'2','Sorcier':'4','Moine':'5'}
for x in p:
 a,b=x['avant'],x['apres'];budget=sum(v for k,v in a.items() if k!='7')
 assert sum(v for k,v in b.items() if k!='7')==budget,x['id']
 assert b.get('7')==a.get('7'),x['id']
 assert all(isinstance(v,int) and v>0 for v in b.values())
 if x['position'] in [5,6]:assert b.get('1',0)>=1,x['id']
 if x['position']==1:assert not b.get('1') and not b.get('7')
 if x['famille']=='arc' and budget>=10:assert b['3']>b.get('2',0) and b['3']<=.82*budget+1
 if x['famille']=='arbalète' and budget>=10:assert abs(b['3']-b['2'])<=.24*budget+1
byid={x['id']:x for x in p}
assert byid[870]['apres']!=byid[873]['apres']
assert byid[870]['apres']['6']>0 and byid[873]['apres']['5']>byid[873]['apres']['4']
assert 150<sum(bool(x['apres'].get('6')) for x in p)<300
for cl in main:
 roles={x['orientation'] for x in p if x['classe']==cl};assert len(roles)>=8,(cl,roles)
def duplicates(side):
 groups=collections.Counter((x['classe'],x['position'],x['niveau'],x['rarete'],tuple(sorted(x[side].items()))) for x in p if x['niveau']>=50)
 return sum(n-1 for n in groups.values())
assert duplicates('apres')<duplicates('avant')*.1
if len(sys.argv)>1:
 db=json.loads(Path(sys.argv[1]).read_text());stats=collections.defaultdict(dict);items={x['id']:x for x in db['items']}
 for x in db['stats']:stats[x['equipement_id']][str(x['caracteristique_id'])]=x['valeur']
 for x in p:
  assert stats[x['id']]==x['apres'],x['id']
  assert items[x['id']]['description']==x['description'],x['id']
 print('Base : toutes les valeurs et descriptions conformes.')
print('883 budgets conformes ; constitution, arcs/arbalètes, chance et variété contrôlés.')
print(f'Redondances à partir du niveau 50 : {duplicates("avant")} → {duplicates("apres")}.')
