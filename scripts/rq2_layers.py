import json,collections
P='/mnt/project-files/sms/raw/screen_pool.json'
D=json.load(open(P)); inc=[r for r in D if r['screen']=='include']; N=len(inc)
pref={'ER':0,'EX':1,'VR':2,'SP':3,'PH':4}
def reps(ids,k=5):
    rs=sorted([r for r in inc if r['id'] in ids],key=lambda r:(pref[r['cls']['rtype']],r['id'])); return ','.join(r['id'] for r in rs[:k])
def layers(r):
    c=r['cls']; b=set(c['backend'].split(';')); i=set(c['infra'].split(';')); p=set(c['patterns'].split(';')); L=set()
    if 'BUS' in i or 'EVT' in p: L.add('MSG')
    if b & {'APIS','LEG','ERP','CRM','HR','FIN','ECOM','EDU','OT','HEALTH'}: L.add('MS')
    if c['deployment']=='SLS': L.add('SLS')
    if b & {'DB','DWH','DATA','DOCS'}: L.add('DATA')
    if 'GW' in p or c['deployment']=='GWH' or 'APIM' in i: L.add('APIGW')
    if 'BPM' in b: L.add('BPM')
    if 'IAM' in i: L.add('X_IAM')
    if i & {'POL','APIM'} or 'AUD' in i: L.add('X_GOV')
    if i & {'REG','OBS','K8S'}: L.add('X_OPS')
    return L
for r in inc: r['layers']=sorted(layers(r))
json.dump(D,open(P,'w'),indent=1)
G=collections.defaultdict(set)
for r in inc:
    for l in r['layers']: G[l].add(r['id'])
for k in ['MSG','MS','SLS','DATA','APIGW','BPM','X_IAM','X_GOV','X_OPS']:
    v=G[k]; print(k,len(v),round(100*len(v)/N),reps(v))
print('no layer',[r['id'] for r in inc if not (set(r['layers'])-{'X_IAM','X_GOV','X_OPS'})])
# sub-breakdown microservice
sub=collections.Counter(x for r in inc for x in set(r['cls']['backend'].split(';')) if x in {'APIS','LEG','ERP','CRM','HR','FIN','ECOM','EDU','OT','HEALTH'}); print(sub)
sub=collections.Counter(x for r in inc for x in set(r['cls']['backend'].split(';')) if x in {'DB','DWH','DATA','DOCS'}); print(sub)
