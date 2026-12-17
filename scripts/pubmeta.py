import json,urllib.request,urllib.parse,time,re,sys
P='/mnt/project-files/sms/raw/screen_pool.json'
D=json.load(open(P))
def get(u):
    for i in range(3):
        try: return json.load(urllib.request.urlopen(urllib.request.Request(u,headers={'User-Agent':'research-client'}),timeout=60))
        except Exception: time.sleep(3)
for r in D:
    if r['screen']!='include': continue
    w=None
    if 'openalex.org' in (r.get('url') or ''): w=get('https://api.openalex.org/works/'+r['url'].rsplit('/',1)[1])
    elif r.get('doi'): w=get('https://api.openalex.org/works/doi:'+r['doi'])
    if not w:
        res=get('https://api.openalex.org/works?'+urllib.parse.urlencode({'filter':'title.search:'+re.sub(r'[^\w\s-]',' ',r['title'])[:200],'per_page':1}))
        w=res['results'][0] if res and res.get('results') else None
    if w:
        src=((w.get('primary_location') or {}).get('source') or {})
        r['pub']=dict(date=w.get('publication_date'),type=w.get('type'),src_type=src.get('type'),src=src.get('display_name'),publisher=src.get('host_organization_name'))
    else: r['pub']={}
    print(r['id'],r['pub'],file=sys.stderr); time.sleep(0.15)
json.dump(D,open(P,'w'),indent=1)
