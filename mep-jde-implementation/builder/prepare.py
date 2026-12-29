"""Turn the output of read_packages.py into the two files the builder uses.

usage: python3 -I prepare.py ALL_DIR APPS_DIR
  ALL_DIR   read_packages.py output for the release bundles (every setting at its highest version)
  APPS_DIR  read_packages.py output for the one-app-per-file packages (which app has which settings)
"""
import json,os,re,sys
H=os.path.dirname(os.path.abspath(__file__));L=lambda d,n:json.load(open(os.path.join(d,n)))
cat={}
for k,c in L(sys.argv[1],'config.json').items():
    sw=dict(c['options']) if c['options'] and c['options'][0][0]=='onvalue' else None
    cat[k]=dict(id=k,type=c['type'],desc=c['description'],default=c['default'],cat=c['category'],help=c['help'],env=c['per_environment'],app=c['per_app'],level=c['level'],version=str(c['version']),
        opts=[] if sw else c['options'],extra={x:json.dumps(y) for x,y in sw.items()} if sw else {})
apps={re.sub(r'_\d+(\.package)?$','',k):{'ce':v} for k,v in L(sys.argv[2],'app_config.json').items()}
json.dump(cat,open(os.path.join(H,'catalogue.json'),'w'),indent=0,sort_keys=True)
json.dump(apps,open(os.path.join(H,'app_settings.json'),'w'),sort_keys=True)
print(len(cat),'settings',len(apps),'apps')
