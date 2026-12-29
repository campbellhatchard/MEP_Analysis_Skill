"""Build ../assets/jde-guided-configuration.html from qbank.py, apps.py, tpl.html and catalogue.json. Run validate.py first."""
import json,base64,importlib.util,sys,os
H=os.path.dirname(os.path.abspath(__file__));P=lambda n:os.path.join(H,n)
def L(p):
    s=importlib.util.spec_from_file_location('m',p);m=importlib.util.module_from_spec(s);s.loader.exec_module(m);return m
A=L(P('apps.py'));QB=L(P('qbank.py'));Q=QB.Q
C=json.load(open(P('catalogue.json')));M=json.load(open(P('app_settings.json')))
DT={'Default Text':''}
used=set();out=[]
for q in Q:
    els=q['el'] if isinstance(q['el'],list) else [q['el']];used|=set(els)
    ap=[a for a in A.OV.get(q['id'],A.SEC[q['sec']]) if any(e in M[a]['ce'] for e in els)]
    assert ap,q['id']
    o=None
    if q['o']:
        o=[]
        for lab,eff,v in q['o']:
            d={k:x for k,x in v.items() if k not in('ask','ask2','label','ph','mirror')} if isinstance(v,dict) else {els[0]:v}
            asks=isinstance(v,dict) and ('ask' in v)
            ship=bool(d) and not asks and all(C[k]['default'].strip()==x.strip() for k,x in d.items()) and all(C[a[0]]['default'] not in('Default Text',) for a in (v.get('ask2') or [] if isinstance(v,dict) else []))
            o.append([lab,eff,v,ship])
    out.append(dict(id=q['id'],sec=q['sec'],q=q['q'],why=q['why'],who=q['who'],show=q['show'],note=q['note'],flag=q.get('flag'),els=els,o=o,f=q['f'],apps=ap,lvl=sorted({C[e]['level'] for e in els}),perApp=any(C[e]['app'] for e in els)))
secs=[]
for q in out:
    if q['sec'] not in secs: secs.append(q['sec'])
intro={'General':'Branches, scanning, dates and reasons. These apply across the apps.','Screen behaviour':'How screens respond as people work.','Devices and sign-in':'Scanning, text size and sign-out on the device.','Quantities and decimals':'How numbers are shown, typed and passed to JD Edwards.','Inventory':'Inquiries, adjustments, issues, transfers and lots.','Cycle counting':'Which counts are shown and how differences are handled.','Purchasing and receiving':'What can be received, where it goes and what happens to short or over deliveries.','Receipt routing':'Moving received goods through inspection and staging.','PO approval':'What approvers see and approve.','Picking':'How work is found and how strict the app is with quantities, lots and dates.','Packing':'Carton and pallet numbers, and what packing updates in JD Edwards.','Shipping':'How shipments are found and confirmed.','Customer returns':'Which returns are accepted and where they go.','Directed warehouse moves':'For sites that run JD Edwards Advanced Warehouse Management.','Manufacturing':'Issues, completions, scrap and time.','Kanban':'Kanban replenishment versions.','Fixed assets':'How assets are identified and updated.','License plates':'Tracking stock by one label for a pallet, tote or carton.','Labels and printing':'Whether apps print labels, which templates they use and how long prints are kept.'}
data=dict(schema='ci-mep-jde-config-answers',release='JDE E1 base apps 2026.2.003 on F2 v3.9',sections=secs,intro=intro,q=out,apps=A.APPS,
 **{'def':{e:(DT.get(C[e]['default'],C[e]['default']) or '').strip() for e in used},'meta':{e:[C[e]['level'],int(C[e]['env']),int(C[e]['app'])] for e in used}},
 notasked=QB.NOTASKED,secrets=['JDE_WS_USERID','JDE_WS_PW','EPP_USERNAME','EPP_PASSWORD'])
t=open(P('tpl.html')).read().replace('@@LOGO@@',base64.b64encode(open(P('logo.png'),'rb').read()).decode()).replace('@@DATA@@',json.dumps(data,ensure_ascii=False).replace('</','<\\/'))
out_file=sys.argv[1] if len(sys.argv)>1 else os.path.join(H,'..','assets','jde-guided-configuration.html')
open(out_file,'w').write(t);print(out_file,len(t),'bytes',len(out),'questions',len(used),'settings')
