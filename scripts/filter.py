import json,re,sys
d=json.load(open(sys.argv[1]))
mcp=re.compile(r'model context protocol|\bMCP\b',re.I)
ent=re.compile(r'enterprise|information system|\bERP\b|\bCRM\b|legacy|gateway|business process|middleware|\bSAP\b|salesforce|organi[sz]ational|corporate|industrial|\bESB\b|service bus|iPaaS|API management',re.I)
out=[]
for r in d:
    t=(r['title']+' '+(r['abstract'] or ''))
    if not mcp.search(t): continue
    if not ent.search(t): continue
    if r['year'] and r['year']<2024: continue
    out.append(r)
print(len(d),'->',len(out))
from collections import Counter
print(Counter(r['year'] for r in out)); print(Counter(','.join(sorted(r['sources'])) for r in out))
print('no abstract',sum(1 for r in out if not r['abstract']))
json.dump(out,open(sys.argv[2],'w'),indent=1)
