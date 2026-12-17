import json,collections,csv
P='/mnt/project-files/sms/raw/screen_pool.json'
D=json.load(open(P)); inc=[r for r in D if r['screen']=='include']
perf={'C015':['Increase Resources','Maintain Multiple Copies of Data'],'C025':['Introduce Concurrency'],'C028':['Increase Resources'],
 'C046':['Introduce Concurrency'],'C052':['Increase Efficiency'],'C063':['Increase Resources'],'C077':['Bound Execution Times'],
 'C085':['Maintain Multiple Copies of Data'],'C094':['Increase Resources'],'C119':['Introduce Concurrency'],'C127':['Maintain Multiple Copies of Data'],
 'C192':['Manage Work Requests'],'C226':['Reduce Computational Overhead'],'C234':['Increase Resources','Introduce Concurrency'],
 'C270':['Reduce Computational Overhead'],'C306':['Reduce Computational Overhead'],'C317':[]}
safety={'C014':['Limit Consequences','Barrier','Sanity Checking'],'C142':['Barrier','Limit Consequences'],'C138':['Barrier'],'C054':['Barrier']}
integ_extra={'C075':['Use an Intermediary','Tailor Interface'],'C299':['Adhere to Standards','Discover'],'C303':['Adhere to Standards','Tailor Interface'],'C046':['Use an Intermediary'],'C119':['Use an Intermediary','Orchestrate']}
integrity={'C007','C117','C118','C128','C184','C322','C246'}
avail={'C077':['Exception Handling']}
for r in inc:
    c=r['cls']; con=set(c['concerns'].split(';'))-{'-'}; pat=set(c['patterns'].split(';')); infra=set(c['infra'].split(';'))
    Q=collections.defaultdict(list)
    def add(q,*t):
        for x in t:
            if x not in Q[q]: Q[q].append(x)
    if 'AUTH' in con:
        if 'IAM' in infra: add('Security','Identify Actors')
        add('Security','Authenticate Actors','Authorize Actors')
    if 'GW' in pat and 'POL' in infra: add('Security','Limit Access')
    if 'SAFE' in con and r['id'] not in ('C014','C142'):
        add('Security','Validate Input')
        if r['id'] in integrity: add('Security','Verify Message Integrity')
    if r['id']=='C126': add('Security','Limit Exposure')
    if 'PRIV' in con or r['id']=='C276': add('Security','Limit Exposure')
    if r['id'] in ('C034','C322'): add('Security','Encrypt Data')
    if 'TEN' in con: add('Security','Separate Entities')
    if 'AUD' in con or 'COMP' in con: add('Security','Audit')
    if r['id']=='C184': add('Security','Nonrepudiation')
    if r['id']=='C286': add('Security','Detect Intrusion')
    if 'PERF' in con: Q['Performance'].extend(perf.get(r['id'],[])) or Q['Performance']
    if r['id'] in safety: add('Safety',*safety[r['id']])
    if r['id'] in avail: add('Availability',*avail[r['id']])
    if 'SEM' in con or 'GEN' in pat: add('Integrability','Tailor Interface')
    if 'DOM' in pat: add('Integrability','Abstract Common Services')
    if 'DISC' in con: add('Integrability','Discover')
    if 'DISC' in con and 'GW' in pat: add('Integrability','Use an Intermediary')
    if 'SEM' in con and 'ORCH' in pat: add('Integrability','Orchestrate')
    if r['id'] in integ_extra: add('Integrability',*integ_extra[r['id']])
    r['qa']={k:v for k,v in Q.items()}
json.dump(D,open(P,'w'),indent=1)
qa=collections.Counter(q for r in inc for q in r['qa']); print(qa, 'none:',sum(1 for r in inc if not r['qa']))
tac=collections.defaultdict(collections.Counter)
for r in inc:
    for q,ts in r['qa'].items():
        for t in ts: tac[q][t]+=1
for q in tac: print(q,tac[q].most_common())
print('no QA:',[r['id'] for r in inc if not r['qa']])
# update extraction csv
rows=list(csv.reader(open('/mnt/project-files/sms/extraction.csv')))
h=rows[0]
if 'quality_attributes' not in h: h+= ['quality_attributes','tactics']
idx={r['id']:r for r in inc}
out=[h]
for row in rows[1:]:
    r=idx[row[0]]; row=row[:13]+['; '.join(r['qa']),'; '.join(f"{q}: {', '.join(t)}" for q,t in r['qa'].items())]; out.append(row)
csv.writer(open('/mnt/project-files/sms/extraction.csv','w',newline='')).writerows(out)
