import json,csv,re,collections
inc=[r for r in json.load(open('/mnt/project-files/sms/raw/screen_pool.json')) if r['screen']=='include']
bbl=open('/tmp/build/main.bbl').read()
keys=re.findall(r'\\bibitem\[[^\]]*\]%?\s*\{([^}]+)\}',bbl,re.S)
num={k:i+1 for i,k in enumerate(keys)}
def ex(r):
    c=r['cls']
    if 'GW' in c['patterns'].split(';') or c['deployment']=='GWH': return 'Gateway hub'
    return {'LOC':'Local stdio','SLS':'Edge / serverless','REM':'Team remote service'}.get(c['deployment'],'Not stated')
AP={'WR':'Wrapper / adapter','ORCH':'Agent orchestration','DOM':'Domain-oriented facade','NAT':'Vendor-native endpoint','GEN':'Spec-driven generation','EVT':'Event-driven bridge'}
order=['WR','ORCH','DOM','NAT','GEN','EVT']
QO=['Security','Integrability','Performance','Safety','Availability']
rows=[]
for r in sorted(inc,key=lambda r:num.get(r['id'],999)):
    p=set(r['cls']['patterns'].split(';'))
    qa=r['qa'] or {}
    rows.append({'ref_no':num.get(r['id'],''),'study_id':r['id'],'title':r['title'],'year':r['year'],'venue':r['venue'],
     'rq1_reference_pattern':ex(r),'rq1_additional_patterns':'; '.join(AP[k] for k in order if k in p) or 'None',
     'rq2_quality_attributes':'; '.join(q for q in QO if q in qa) or 'None',
     'rq2_tactics':' | '.join(f"{q}: {', '.join(qa[q])}" for q in QO if q in qa) or 'None',
     'doi':r.get('doi') or '','url':r.get('url') or ''})
out='/mnt/project-files/sms/study_mapping_rq1_rq2.csv'
with open(out,'w',newline='',encoding='utf-8-sig') as f:
    w=csv.DictWriter(f,fieldnames=list(rows[0]));w.writeheader();w.writerows(rows)
print(len(rows),sum(1 for r in rows if r['ref_no']==''))
print(collections.Counter(r['rq1_reference_pattern'] for r in rows))
print(collections.Counter(a for r in rows for a in r['rq1_additional_patterns'].split('; ')))
print(collections.Counter(a for r in rows for a in r['rq2_quality_attributes'].split('; ')))
