import json,re,sys,csv
P='/mnt/project-files/sms/raw/screen_pool.json'
d=json.load(open(P))
inc=set('C007 C008 C014 C015 C019 C021 C025 C028 C030 C046 C048 C051 C052 C054 C063 C066 C068 C070 C075 C077 C078 C079 C085 C087 C090 C093 C094 C113 C114 C115 C117 C118 C119 C120 C122 C126 C127 C128 C129 C130 C131 C136 C138 C139 C142 C149 C158 C159 C164 C166 C173 C177 C182 C184 C192 C205 C210 C213 C218 C225 C226 C228 C229 C234 C235 C238 C239 C244 C254 C260 C262 C263 C268 C269 C270 C272 C275 C276 C278 C286 C289 C298 C299 C301 C303 C304 C306 C314 C317 C322 C326 C327 C328 C329 C330 C331 C332'.split())
secondary=set('C004 C017 C018 C204 C209 C280 C311'.split())
repo=re.compile(r'zenodo|figshare|code ocean|osf|theseus|aaltodoc|kth|diva|nva|doria|tampere|portuguese national|repositorio|porto@iris|odu digital|apress|libra',re.I)
rows=[]
for r in d:
    v=r['venue'] or ''
    if repo.search(v): dec,why='exclude','EC4 not peer-reviewed article/preprint (repository deposit, thesis or book)'
    elif r['id'] in secondary: dec,why='exclude','EC3 secondary study (used as related work)'
    elif r['id'] in inc: dec,why='include',''
    else: dec,why='exclude','EC1 not about exposing enterprise/organisational systems or services via MCP'
    r['screen']=dec; r['reason']=why; rows.append(r)
json.dump(rows,open(P,'w'),indent=1)
with open('/mnt/project-files/sms/screening.csv','w',newline='') as f:
    w=csv.writer(f); w.writerow(['id','year','venue','title','decision','reason','doi','url'])
    for r in rows: w.writerow([r['id'],r['year'],r['venue'],r['title'],r['screen'],r['reason'],r.get('doi') or '',r.get('url') or ''])
from collections import Counter
print(Counter((r['screen'],r['reason'][:3]) for r in rows))
print('inc but repo:', [r['id'] for r in rows if r['id'] in inc and r['screen']=='exclude'])
