import json, sys, time, urllib.parse, urllib.request
OUT=sys.argv[1]
recs={r_k:r for r_k,r in []}
data=json.load(open(OUT))
for r in data: recs[''.join(c for c in r['title'].lower() if c.isalnum())[:80]]=r
def add(src,title,abstract,year,doi,url,venue):
    key=''.join(c for c in title.lower() if c.isalnum())[:80]
    r=recs.setdefault(key,dict(title=' '.join(title.split()),abstract=(abstract or '').strip(),year=year,doi=doi,url=url,venue=venue,sources=[]))
    if src not in r['sources']: r['sources'].append(src)
    if not r['abstract'] and abstract: r['abstract']=abstract
    if not r.get('doi') and doi: r['doi']=doi
def get(u):
    for i in range(4):
        try: return json.load(urllib.request.urlopen(urllib.request.Request(u,headers={'User-Agent':'research-client'}),timeout=120))
        except Exception as e: print('retry',e,file=sys.stderr); time.sleep(5*(i+1))
    return None
def inv(ii):
    if not ii: return ''
    return ' '.join(w for p,w in sorted((p,w) for w,ps in ii.items() for p in ps))
n0=len(recs)
terms=['enterprise','"information system"','integration','gateway','legacy','ERP','governance','"business process"','interoperability','middleware']
for t in terms:
    for page in range(1,6):
        u='https://api.openalex.org/works?'+urllib.parse.urlencode({'filter':f'title_and_abstract.search:"model context protocol" {t},from_publication_date:2024-11-01','per_page':200,'page':page})
        d=get(u)
        if not d or not d['results']: break
        for w in d['results']:
            if w.get('title'): add('OpenAlex',w['title'],inv(w.get('abstract_inverted_index')),w.get('publication_year'),(w.get('doi') or '').replace('https://doi.org/','') or None,w.get('id'),((w.get('primary_location') or {}).get('source') or {}).get('display_name'))
        print('oa',t,page,d['meta']['count'],file=sys.stderr)
        if page*200>=d['meta']['count']: break
print('openalex+',len(recs)-n0,file=sys.stderr); n0=len(recs)
q='"model context protocol" + (enterprise | "information system" | "information systems" | integration | gateway | legacy | ERP | CRM | governance | "business process" | interoperability | middleware)'
token=None
while True:
    p={'query':q,'fields':'title,abstract,year,externalIds,venue,url','year':'2024-2026'}
    if token: p['token']=token
    d=get('https://api.semanticscholar.org/graph/v1/paper/search/bulk?'+urllib.parse.urlencode(p))
    if not d: break
    for w in d.get('data',[]):
        if w.get('title'): add('S2',w['title'],w.get('abstract'),w.get('year'),(w.get('externalIds') or {}).get('DOI'),w.get('url'),w.get('venue'))
    print('s2',d.get('total'),len(recs),file=sys.stderr)
    token=d.get('token')
    if not token: break
    time.sleep(1.5)
print('s2+',len(recs)-n0,file=sys.stderr)
json.dump(list(recs.values()),open(OUT,'w'),indent=1)
