import json,urllib.request,urllib.parse,time,re,sys
P='/mnt/project-files/sms/raw/screen_pool.json'
d=json.load(open(P))
def get(u):
    for i in range(3):
        try: return json.load(urllib.request.urlopen(urllib.request.Request(u,headers={'User-Agent':'research-client'}),timeout=60))
        except Exception as e: time.sleep(3)
for r in d:
    if r['screen']!='include' or r.get('authors'): continue
    w=None
    if r.get('url','') and 'openalex.org' in (r.get('url') or ''):
        w=get('https://api.openalex.org/works/'+r['url'].rsplit('/',1)[1])
    if not w:
        res=get('https://api.openalex.org/works?'+urllib.parse.urlencode({'filter':'title.search:'+re.sub(r'[^\w\s-]',' ',r['title'])[:200],'per_page':1}))
        w=res['results'][0] if res and res['results'] else None
    if w:
        r['authors']=[a['author']['display_name'] for a in w.get('authorships',[])]
        r['doi']=r.get('doi') or ((w.get('doi') or '').replace('https://doi.org/','') or None)
        r['venue']=r.get('venue') or (((w.get('primary_location') or {}).get('source') or {}).get('display_name'))
    print(r['id'],len(r.get('authors') or []),file=sys.stderr)
    time.sleep(0.15)
json.dump(d,open(P,'w'),indent=1)
