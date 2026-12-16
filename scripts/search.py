import json, sys, time, urllib.parse, urllib.request, xml.etree.ElementTree as ET
OUT = sys.argv[1]
terms = ['enterprise','"information system"','"information systems"','integration','gateway','legacy','ERP','CRM','governance','"business process"','middleware','interoperability']
recs = {}
def add(src, title, abstract, year, doi, url, venue):
    key = ''.join(c for c in title.lower() if c.isalnum())[:80]
    r = recs.setdefault(key, dict(title=title.strip(), abstract=(abstract or '').strip(), year=year, doi=doi, url=url, venue=venue, sources=[]))
    if src not in r['sources']: r['sources'].append(src)
    if not r['abstract'] and abstract: r['abstract']=abstract
    if not r['doi'] and doi: r['doi']=doi
# arXiv
q = 'abs:"model context protocol" AND (' + ' OR '.join('abs:'+t for t in terms) + ')'
url = 'https://export.arxiv.org/api/query?' + urllib.parse.urlencode(dict(search_query=q, start=0, max_results=1000))
x = urllib.request.urlopen(url, timeout=120).read()
ns={'a':'http://www.w3.org/2005/Atom'}
root=ET.fromstring(x)
for e in root.findall('a:entry',ns):
    add('arXiv', ' '.join(e.find('a:title',ns).text.split()), ' '.join(e.find('a:summary',ns).text.split()), int(e.find('a:published',ns).text[:4]), None, e.find('a:id',ns).text, 'arXiv')
print('arxiv', len(recs), file=sys.stderr)
json.dump(list(recs.values()), open(OUT,"w"), indent=1); sys.exit(0)
def inv(ii):
    if not ii: return ''
    pos=[(p,w) for w,ps in ii.items() for p in ps]; return ' '.join(w for p,w in sorted(pos))
n0=len(recs)
for t in ['enterprise','information system','integration','gateway','legacy','ERP','governance','business process','interoperability']:
    cursor='*'
    while cursor:
        u='https://api.openalex.org/works?'+urllib.parse.urlencode({'search':f'"model context protocol" {t}','filter':'from_publication_date:2024-11-01','per_page':200,'cursor':cursor})
        d=json.load(urllib.request.urlopen(u,timeout=120))
        for w in d['results']:
            if not w.get('title'): continue
            add('OpenAlex', w['title'], inv(w.get('abstract_inverted_index')), w.get('publication_year'), (w.get('doi') or '').replace('https://doi.org/','') or None, w.get('id'), ((w.get('primary_location') or {}).get('source') or {}).get('display_name'))
        cursor=d['meta'].get('next_cursor') if d['results'] else None
        time.sleep(0.2)
print('openalex+', len(recs)-n0, file=sys.stderr)
json.dump(list(recs.values()), open(OUT,'w'), indent=1)
