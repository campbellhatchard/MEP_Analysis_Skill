"""Check every question against the catalogue: unknown or duplicate settings, bad option values, wrong defaults."""
import os;H=os.path.dirname(os.path.abspath(__file__));P=lambda n:os.path.join(H,n)
import sys,json,importlib.util
sp=importlib.util.spec_from_file_location('qb',P('qbank.py'));qb=importlib.util.module_from_spec(sp);sp.loader.exec_module(qb)
C=json.load(open(P('catalogue.json')));M=json.load(open(P('app_settings.json')))
used=set();err=[]
def val(k,v):
    c=C[k]
    if c['type']=='Dropdown' and v not in [o[1] for o in c['opts']]: err.append((k,'badopt',v,c['opts']))
    if c['type']=='Switch':
        on=[json.loads(c['extra'][x]) for x in('onvalue','offvalue')]
        if v not in on: err.append((k,'badswitch',v,on))
ids=set()
for q in qb.Q:
    if q['id'] in ids: err.append(('dupid',q['id']))
    ids.add(q['id'])
    els=q['el'] if isinstance(q['el'],list) else [q['el']]
    q['els']=els
    for e in els:
        if e not in C: err.append(('missing',e)); continue
        if e in used: err.append(('dup',e))
        used.add(e)
    for lab,eff,v in (q['o'] or []):
        d=v if isinstance(v,dict) else {els[0]:v}
        for k,x in d.items():
            if k in('ask','label','ph','mirror'): continue
            if k=='ask2':
                for a in x:
                    if a[0] not in C: err.append(a[0])
                continue
            val(k,x)
    if q['f']:
        m=[a[0] for a in q['f'].get('multi',[])] or els
        if set(m)!=set(els): err.append(('fmap',q['id'],m,els))
        for a in q['f'].get('multi',[]):
            d=C[a[0]]['default']
            if d.strip()!=a[2] and d not in('Default Text',): err.append(('phdiff',a[0],d,a[2]))
    for k,vs in (q['show'] or {}).items():
        t=[x for x in qb.Q if x['id']==k]
        if not t or any(v not in [o[0] for o in t[0]['o']] for v in vs): err.append(('show',q['id'],k,vs))
print(len(qb.Q),len(used));print(*err,sep='\n')
print('UNUSED',[k for k in C if k not in used and not k.startswith('FASTG2')])

sys.exit(1 if err else 0)
