import json,csv,collections
P='/mnt/project-files/sms/raw/screen_pool.json'
d={r['id']:r for r in json.load(open(P))}
# second-stage exclusions after reading abstracts
ex2={'C113':'EC5 no abstract/full text retrievable','C129':'EC5 no abstract/full text retrievable','C130':'EC5 no abstract/full text retrievable','C166':'EC5 no abstract/full text retrievable','C244':'EC5 no abstract/full text retrievable','C268':'EC5 no abstract/full text retrievable','C298':'EC5 no abstract/full text retrievable','C329':'EC5 no abstract/full text retrievable',
 'C019':'EC3 secondary study','C159':'EC1 not about exposing enterprise systems','C164':'EC1 not about exposing enterprise systems','C238':'EC1 not about exposing enterprise systems','C235':'EC1 not about exposing enterprise systems','C117':'EC1 not about exposing enterprise systems'}
# id: (patterns, deployment, backend EIS, infra EIS, concerns, research type, domain)
C={
'C007':('GW','GWH','-','IAM;POL;AUD','SAFE;TEN;AUTH;AUD','VR','cross'),
'C008':('GW','GWH','APIS','IAM;POL;AUD;REG','AUTH;AUD','ER','cross'),
'C014':('WR;DOM','REM','HEALTH;OT','POL','SAFE;HITL','VR','health'),
'C015':('WR','REM','DB','IAM;K8S','AUTH;PERF','ER','cross'),
'C021':('ORCH;GW','GWH','APIS','REG;AUD;POL','AUD;AUTH;SAFE','VR','cross'),
'C025':('ORCH;WR','REM','HR','-','PERF','SP','HR'),
'C028':('ORCH;WR','SLS','DATA','K8S','PERF','SP','data'),
'C030':('WR','REM','HR','IAM','AUTH','VR','logistics'),
'C046':('EVT;WR','REM','BPM','BUS','PERF','ER','cross'),
'C048':('ORCH;WR','REM','ECOM','-','-','SP','commerce'),
'C051':('ORCH;WR','REM','CRM;DATA','-','SEM','SP','marketing'),
'C052':('WR','LOC','OT;DB','-','PRIV;PERF','VR','industry'),
'C054':('WR;NAT;GW','GWH','CRM','IAM;POL;AUD','AUTH;PRIV;AUD;HITL','SP','cross'),
'C063':('WR','SLS','APIS','K8S','PERF','VR','cross'),
'C066':('WR','REM','DWH;DATA','POL;AUD','COMP;AUD;AUTH','SP','data'),
'C068':('WR','LOC','OT','-','SEM','VR','industry'),
'C070':('NAT','REM','DB;DWH','-','SEM;AUTH','PH','data'),
'C075':('GW;WR','REM','DATA','POL;REG','COMP;AUTH','VR','data'),
'C077':('GW','REM','APIS','IAM','AUTH;PERF;SEM','EX','cross'),
'C078':('WR;DOM','REM','APIS;LEG','APIM','SEM;AUTH','SP','cross'),
'C079':('WR','REM','LEG;APIS','-','SEM','SP','media'),
'C085':('GW','REM','DOCS;DB','-','PERF;SEM','VR','cross'),
'C087':('GW;WR','REM','DB','POL','PRIV','VR','cross'),
'C090':('WR;DOM','REM','DATA','POL;REG','COMP;AUTH;HITL','ER','data'),
'C093':('GEN','REM','APIS','APIM','SEM','VR','cross'),
'C094':('GEN;WR','SLS','APIS','-','PERF','SP','cross'),
'C114':('GW','GWH','-','IAM;POL;AUD','SAFE;AUTH;AUD','PH','cross'),
'C115':('GW','GWH','DOCS;DB','IAM;POL','AUTH;PRIV','SP','cross'),
'C118':('GW','GWH','-','POL;APIM','SAFE;AUTH','VR','cross'),
'C119':('EVT','REM','BPM;APIS','BUS','PERF','SP','cross'),
'C120':('WR;ORCH','REM','APIS','-','SEM','SP','cross'),
'C122':('GW','GWH','-','REG','DISC;PRIV','VR','cross'),
'C126':('DOM','REM','DB','-','SEM;SAFE','VR','data'),
'C127':('GW;WR','REM','ERP','-','PERF;SEM','VR','ERP'),
'C128':('GW','GWH','-','POL;REG','SAFE;DISC','VR','cross'),
'C131':('GW','GWH','DATA','POL;AUD','AUD;COMP','VR','data'),
'C136':('WR','-','APIS','-','-','ER','cross'),
'C138':('WR','REM','DB','-','HITL;SAFE','SP','data'),
'C139':('GW','GWH','-','REG','DISC','ER','cross'),
'C142':('WR;DOM','LOC','OT','POL','SAFE;HITL','VR','industry'),
'C149':('ORCH;WR','REM','HR','-','-','SP','HR'),
'C158':('ORCH;WR','REM','HEALTH','-','-','VR','health'),
'C173':('WR;DOM;GW;ORCH','REM','APIS','-','SEM','EX','cross'),
'C177':('WR;ORCH','REM','OT;BPM','-','HITL','VR','industry'),
'C182':('WR','REM','HEALTH','IAM','PRIV;AUTH','SP','health'),
'C184':('GW','REM','-','POL;AUD','SAFE;AUD','VR','cross'),
'C192':('GW','GWH','ECOM','IAM','AUTH;TEN;PERF','VR','commerce'),
'C205':('ORCH','-','FIN','-','COMP','PH','finance'),
'C210':('GW;DOM','REM','DWH','IAM;POL;AUD','AUTH;AUD','SP','data'),
'C213':('WR','-','APIS','-','-','PH','cross'),
'C218':('WR','-','FIN','-','-','PH','finance'),
'C225':('ORCH;WR','REM','EDU','-','-','VR','education'),
'C226':('NAT','REM','DB','IAM','PERF;AUTH','VR','data'),
'C228':('ORCH;WR','REM','APIS','-','SEM','SP','cross'),
'C229':('NAT','REM','BPM;DB','-','SEM','VR','BPM'),
'C234':('ORCH','SLS','-','K8S','PERF','VR','cross'),
'C254':('GW','LOC','-','POL','PRIV','VR','cross'),
'C260':('ORCH;GW','REM','DOCS;APIS','POL','TEN;AUTH','VR','cross'),
'C262':('ORCH;WR','REM','FIN;DB','AUD','COMP;AUD','SP','finance'),
'C263':('GW','GWH','-','REG','DISC','ER','cross'),
'C269':('NAT','REM','CRM','IAM','AUTH','PH','cross'),
'C270':('GW;GEN','GWH','LEG;APIS','REG','DISC;PERF','ER','cross'),
'C272':('ORCH;GW','REM','-','IAM;POL','AUTH;AUD','PH','cross'),
'C275':('GW','GWH','HEALTH','APIM;IAM;POL','AUTH;PRIV;COMP','VR','health'),
'C276':('GW','GWH','-','POL','SAFE;PRIV','VR','cross'),
'C278':('GW','-','-','IAM;POL;REG','SAFE;COMP','PH','cross'),
'C286':('GW','-','-','REG;OBS','AUD;DISC','SP','cross'),
'C289':('GW','GWH','-','IAM;OBS','AUTH;SAFE','SP','cross'),
'C299':('GW;WR','-','APIS','APIM;REG','COMP;DISC','PH','cross'),
'C301':('GW;WR;ORCH','-','APIS','IAM;POL;AUD','AUTH;AUD;COMP','PH','cross'),
'C303':('WR','-','APIS','APIM','SEM','PH','cross'),
'C304':('NAT;WR','LOC','DWH','-','-','EX','data'),
'C306':('WR;DOM','REM','APIS','-','SEM;PERF','SP','cross'),
'C314':('GW','REM','-','AUD;OBS','AUD;HITL','SP','cross'),
'C317':('WR;GW','-','APIS','IAM','AUTH;SAFE;PERF','ER','cross'),
'C322':('GW','REM','DB','-','SAFE;PRIV','VR','data'),
'C326':('GW','-','-','IAM;POL','AUTH;SAFE','PH','cross'),
'C327':('GW','-','-','IAM;POL','AUTH;SAFE','SP','cross'),
'C328':('GW','GWH','-','IAM;REG','AUTH;DISC','VR','cross'),
'C330':('GW','-','-','IAM','AUTH','PH','cross'),
'C331':('GW','REM','HEALTH','IAM;POL','AUTH;HITL;PRIV','VR','health'),
'C332':('GW','GWH','-','IAM;POL','AUTH;SAFE','VR','cross'),
'C040':None,
}
rows=[]
for i,r in d.items():
    if r['screen']!='include': continue
    if i in ex2: r['screen']='exclude'; r['reason']=ex2[i]; continue
    c=C.get(i)
    if not c: print('MISSING',i,r['title'][:80]); continue
    r['cls']=dict(zip(['patterns','deployment','backend','infra','concerns','rtype','domain'],c))
json.dump(list(d.values()),open(P,'w'),indent=1)
inc=[r for r in d.values() if r['screen']=='include']
print('final included',len(inc))
def cnt(k):
    c=collections.Counter()
    for r in inc:
        for v in r['cls'][k].split(';'):
            if v!='-': c[v]+=1
    return c
for k in ['patterns','deployment','backend','infra','concerns','rtype','domain']: print(k,cnt(k).most_common())
print('year',collections.Counter(r['year'] for r in inc))
with open('/mnt/project-files/sms/extraction.csv','w',newline='') as f:
    w=csv.writer(f); w.writerow(['id','year','venue','title','patterns','deployment','backend_EIS','infra_EIS','concerns','research_type','domain','doi','url'])
    for r in sorted(inc,key=lambda r:r['id']):
        c=r['cls']; w.writerow([r['id'],r['year'],r['venue'],r['title'],c['patterns'],c['deployment'],c['backend'],c['infra'],c['concerns'],c['rtype'],c['domain'],r.get('doi') or '',r.get('url') or ''])
with open('/mnt/project-files/sms/screening.csv','w',newline='') as f:
    w=csv.writer(f); w.writerow(['id','year','venue','title','decision','reason','doi','url'])
    for r in sorted(d.values(),key=lambda r:r['id']): w.writerow([r['id'],r['year'],r['venue'],r['title'],r['screen'],r['reason'],r.get('doi') or '',r.get('url') or ''])
