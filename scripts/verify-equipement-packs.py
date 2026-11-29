#!/usr/bin/env python3
"""Validate imported asset coverage, budgets, class mappings, and image replacements.
Pass a JSONL catalogue export (id, nom, icone, position, niveau, rarete) as argv[1].
Database values for new items are also checked by the importer's read-only second run.
"""
import collections
import hashlib
import json
from pathlib import Path
import sys
root=Path(__file__).resolve().parents[1]
m=json.loads((root/'seeds/lots/equipement-001.json').read_text())
folders={1:'bras-droit',2:'bras-gauche',3:'corps',4:'cou',5:'jambes',6:'pieds',7:'tete'}
base=root/'alcazan-front-prod/public/img/equipement'
items=m['items'];assert len(items)==915 and len(m['aliases'])==50
assert len({x['sha256'] for x in items})==915
assert len({x['key'] for x in items})==915
bykey={x['key']:x for x in items}
for x in items:
 f=base/folders[x['position']]/x['icone']
 assert hashlib.sha256(f.read_bytes()).hexdigest()==x['sha256'],f
 assert x['classes'] and set(x['classes'])<={1,2,4,5}
 if x['operation']=='reuse':continue
 coeff=[40,50,60,70,85][x['rarete']-1];budget=5*x['niveau']*coeff//100
 assert budget==x['budgetSet']
 weights=m['regles']['poids'];caps=[budget*w//100 for w in weights]
 for i in sorted(range(7),key=lambda i:(-(budget*weights[i]%100),i))[:budget-sum(caps)]:caps[i]+=1
 assert sum(v for k,v in x['caracteristiques'].items() if k!='7')==caps[m['regles']['ordreEmplacements'].index(x['position'])],x['key']
 assert all(v>0 for v in x['caracteristiques'].values())
 if x['position'] in [5,6]:assert x['caracteristiques'].get('1',0)>=1
 if x['position']==1:assert '1' not in x['caracteristiques'] and '7' not in x['caracteristiques']
for a in m['aliases']:assert bykey[a['canonical']]['sha256']==a['sha256']
for f in m['anciensFichiers']:assert not (base/f).exists(),f
if len(sys.argv)>1:
 rows=[json.loads(s) for s in Path(sys.argv[1]).read_text().splitlines()];db={r['id']:r for r in rows}
 for row in rows:assert (base/folders[row['position']]/row['icone']).is_file(),row
 for x in items:
  for id in x['dbIds']:
   assert db[id]['icone']==x['icone'] and db[id]['position']==x['position'],x['key']
 for c in m['remplacements']:assert db[c['id']]['icone']==c['icone'] and db[c['id']]['position']==c['position']
 print(f'{len(rows)} équipements en base, toutes les images présentes.')
print('915 visuels uniques ; 50 alias ; budgets, emplacements et constitution vérifiés.')
