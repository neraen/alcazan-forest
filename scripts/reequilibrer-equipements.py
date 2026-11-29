#!/usr/bin/env python3
"""Prepare a deterministic, reviewed v2 stat plan; does not write to the database.
Usage: python3 scripts/reequilibrer-equipements.py
Reads the import manifest. Plan contains before/after values for guarded application.
"""
import collections
import copy
import hashlib
import json
from pathlib import Path
ROOT=Path(__file__).resolve().parents[1]

def split(total,weights):
    vals=[total*w//sum(weights) for w in weights]
    for k in sorted(range(len(weights)),key=lambda k:(-(total*weights[k]%sum(weights)),k))[:total-sum(vals)]:vals[k]+=1
    return vals

def profiles(x):
    """Profiles are MAIN / SECONDARY / CONSTITUTION / LUCK; armor stays separate."""
    name=x['nom'].lower();cl=x['classePrincipale'];slot=x['position']
    if slot==1:
        if name.startswith('arbalète'):
            return 'arbalète', [('Tir régulier',[52,48,0,0]),('Tir patient',[48,52,0,0]),('Tir ajusté',[56,44,0,0]),('Mécanisme de fortune',[48,42,0,10])]
        if name.startswith('arc '):
            return 'arc', [('Tir puissant',[72,28,0,0]),('Tir précis',[65,35,0,0]),('Tir audacieux',[76,24,0,0]),('Archer de fortune',[64,24,0,12])]
        if cl=='Archer':
            if name.startswith('dague'):
                return 'dague', [('Lame précise',[56,44,0,0]),('Lame vive',[66,34,0,0]),('Lame de fortune',[54,28,0,18]),('Frappe mesurée',[60,40,0,0])]
            return 'arme légère',[('Précision',[57,43,0,0]),('Frappe vive',[68,32,0,0]),('Fortune',[56,30,0,14])]
        if cl=='Guerrier':
            if any(w in name for w in ['hache','marteau','masse','massue','fléau']):
                return 'arme lourde',[('Impact puissant',[74,26,0,0]),('Impact maîtrisé',[63,37,0,0]),('Impact de fortune',[64,25,0,11])]
            if any(w in name for w in ['lance','hallebarde','pique','trident','glaive']):
                return 'arme d’hast',[('Allonge maîtrisée',[55,45,0,0]),('Percée',[67,33,0,0]),('Garde précise',[51,49,0,0]),('Percée de fortune',[57,30,0,13])]
            return 'lame',[('Escrime',[54,46,0,0]),('Assaut',[68,32,0,0]),('Contre-attaque',[59,41,0,0]),('Lame de fortune',[57,29,0,14])]
        if cl=='Sorcier':
            if any(w in name for w in ['givre','glace','marée','eau','azur']):
                return 'magie maîtrisée',[('Maîtrise patiente',[43,57,0,0]),('Maîtrise équilibrée',[51,49,0,0]),('Maîtrise de fortune',[43,45,0,12])]
            if any(w in name for w in ['flamme','braise','ardent','embras','écarlate']):
                return 'magie ardente',[('Puissance canalisée',[70,30,0,0]),('Braise mesurée',[62,38,0,0]),('Braise de fortune',[60,26,0,14])]
            if any(w in name for w in ['crist','prisme','perle','gemme','émeraude','améthyste']):
                return 'magie cristalline',[('Résonance équilibrée',[54,46,0,0]),('Résonance de fortune',[50,30,0,20]),('Résonance précise',[46,54,0,0])]
            return 'magie arcanique',[('Puissance mesurée',[64,36,0,0]),('Concentration',[45,55,0,0]),('Fortune arcanique',[52,30,0,18]),('Équilibre arcanique',[55,45,0,0])]
        return 'arme monastique',[('Soutien concentré',[66,34,0,0]),('Frappe céleste',[34,66,0,0]),('Discipline mixte',[52,48,0,0]),('Discipline de fortune',[46,38,0,16])]
    # Characteristic compromises differ substantially; visual cues determine preferred role.
    defensive=any(w in name for w in ['plaques','grèves','cuirasse','écu','pavois','bouclier','soleret','casque','heaume','gantelet','maille'])
    lucky=any(w in name for w in ['anneau','chevalière','collier','pendentif','boucles','amulette','gemme','perle','cartes'])
    if slot==4:
        return 'talisman',[('Puissance sobre',[62,38,0,0]),('Équilibre',[48,52,0,0]),('Fortune',[40,30,0,30]),('Fortune mesurée',[50,30,0,20])]
    if cl=='Guerrier':
        pool=[('Assaut protégé',[54,21,25,0]),('Garde polyvalente',[37,28,35,0]),('Rempart',[27,20,53,0]),('Garde de fortune',[32,23,25,20])]
    elif cl=='Sorcier':
        pool=[('Puissance protégée',[52,23,25,0]),('Maîtrise durable',[30,42,28,0]),('Résilience',[36,24,40,0]),('Fortune arcanique',[34,26,20,20])]
    elif cl=='Moine':
        pool=[('Frappe protégée',[22,52,26,0]),('Soutien durable',[49,21,30,0]),('Discipline endurante',[36,24,40,0]),('Discipline de fortune',[34,26,20,20])]
    else:
        pool=[('Tir protégé',[52,23,25,0]),('Tir régulier',[35,37,28,0]),('Pisteur endurant',[36,24,40,0]),('Pisteur de fortune',[34,26,20,20])]
    if defensive:return 'protection renforcée',[pool[2],pool[1],pool[0],pool[2]]
    if lucky:return 'ornement',[pool[3],pool[1],pool[3],pool[0]]
    return 'protection souple',pool

def prepare(manifest):
    changes=[];used=collections.defaultdict(set)
    for x in manifest['items']:
        if x['operation']!='create':continue
        before=copy.deepcopy(x['caracteristiques']);budget=sum(v for k,v in before.items() if k!='7')
        family,pool=profiles(x)
        seed=int(hashlib.sha256(x['key'].encode()).hexdigest()[:8],16)
        label,ratios=pool[seed%len(pool)]
        # Explicit examples from the user's screenshots: two distinct intentional builds.
        if x['dbIds'][0]==870:label,ratios='Résonance de fortune',[50,30,0,20]
        if x['dbIds'][0]==873:label,ratios='Maîtrise patiente',[43,57,0,0]
        chosen=ratios.copy();offset=[-3,-1,0,2,3][(seed//7)%5]
        chosen[0]+=offset;chosen[1]-=offset
        # No lottery stat on every item: only the explicit fortune variants carry it.
        # Search nearby integer distributions to avoid identical mid/high-level pieces.
        group=(x['classePrincipale'],x['position'],x['niveau'],x['rarete'])
        candidates=[]
        for d in [0,1,-1,2,-2,3,-3]:
            w=chosen.copy();w[0]+=d;w[1]-=d
            vals=split(budget,w)
            if x['position'] in [5,6] and vals[2]<1:
                donor=max([0,1,3],key=lambda k:vals[k]);vals[donor]-=1;vals[2]=1
            candidates.append((tuple(vals),w))
        vals,actual=next(((v,w) for v,w in candidates if v not in used[group]),candidates[0]);used[group].add(vals)
        main,sec={'Archer':(3,2),'Guerrier':(2,3),'Sorcier':(4,5),'Moine':(5,4)}[x['classePrincipale']]
        after={str(k):v for k,v in zip([main,sec,1,6],vals) if v}
        if '7' in before:after['7']=before['7']
        desc={
            'arbalète':'Son mécanisme favorise un tir régulier : force et dextérité se complètent.',
            'arc':'Un arc qui privilégie la dextérité et la puissance du tir, au prix d’une plus grande variation.',
            'magie maîtrisée':'Un catalyseur qui privilégie la concentration et des incantations plus régulières.',
            'magie ardente':'Un catalyseur tourné vers la puissance, avec assez de concentration pour tempérer ses écarts.',
            'magie cristalline':'Ses cristaux soutiennent une magie mesurée, sans rechercher uniquement le plus haut impact.',
            'arme lourde':'Une arme de choc : la force domine, la dextérité modère les écarts.',
            'arme d’hast':'Une arme qui laisse le choix entre une percée puissante et des frappes mieux maîtrisées.',
            'lame':'Une lame dont la répartition entre force et dextérité dessine le style d’escrime.',
            'dague':'Une lame légère qui échange une partie de sa puissance brute contre précision ou chance.',
            'arme légère':'Une arme légère dont les atouts se partagent entre puissance et régularité.',
            'arme monastique':'Une arme de discipline, entre concentration de soutien et intelligence de frappe.',
            'magie arcanique':'Un catalyseur qui partage ses atouts entre intelligence et concentration.',
            'talisman':'Un ornement qui spécialise le porteur sans remplacer les protections de sa tenue.',
            'ornement':'Un accessoire qui complète les atouts du porteur au prix de compromis entre ses bonus.',
            'protection renforcée':'Une protection qui réserve une part de ses caractéristiques à l’endurance.',
            'protection souple':'Une pièce souple qui partage ses atouts entre combat et endurance.'}[family]
        if after.get('6'):desc+=' Une partie de ses bonus est consacrée à la chance.'
        changes.append({'id':x['dbIds'][0],'key':x['key'],'nom':x['nom'],'icone':x['icone'],'niveau':x['niveau'],'rarete':x['rarete'],'position':x['position'],'classe':x['classePrincipale'],'famille':family,'orientation':label,'ratios':actual,'avant':before,'apres':after,'descriptionAvant':x['description'],'description':desc})
    return changes

if __name__=='__main__':
    path=ROOT/'seeds/lots/equipement-001.json';m=json.loads(path.read_text())
    if m.get('revisionEquilibrage')==2:raise SystemExit('Révision 2 déjà publiée ; utiliser le plan conservé pour rejouer.')
    changes=prepare(m)
    out={'lot':'equipement-001','revision':2,'date':'2026-11-26','changes':changes}
    (ROOT/'seeds/lots/equipement-001-equilibrage-v2.json').write_text(json.dumps(out,ensure_ascii=False,indent=2)+'\n')
    print(f'{len(changes)} équipements ; {sum(bool(x["apres"].get("6")) for x in changes)} avec chance')
    for x in changes:
        if x['id'] in [158,182,183,188,870,873,166]:print(x['id'],x['nom'],x['orientation'],x['avant'],'→',x['apres'])
