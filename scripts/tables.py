import json,collections
P='/mnt/project-files/sms/raw/screen_pool.json'
inc=[r for r in json.load(open(P)) if r['screen']=='include']; N=len(inc)
pref={'ER':0,'EX':1,'VR':2,'SP':3,'PH':4}
def reps(ids,k=5):
    rs=sorted([r for r in inc if r['id'] in ids],key=lambda r:(pref[r['cls']['rtype']],r['id']))
    return ','.join(r['id'] for r in rs[:k])
def ref(r):
    c=r['cls']; s=set()
    if c['deployment']=='LOC': s.add('LOC')
    if c['deployment']=='REM': s.add('REM')
    if c['deployment']=='SLS': s.add('SLS')
    if 'GW' in c['patterns'].split(';') or c['deployment']=='GWH': s.add('GWH')
    if not s: s.add('NONE')
    return s
out={}
for r in inc: r['ref']=ref(r)
def grp(fn): 
    g=collections.defaultdict(set)
    for r in inc:
        for k in fn(r): g[k].add(r['id'])
    return g
G1=grp(lambda r:r['ref']); G1b=grp(lambda r:set(r['cls']['patterns'].split(';'))-{'GW'})
B=grp(lambda r:set(r['cls']['backend'].split(';')+r['cls']['infra'].split(';')+(['AUD'] if 'OBS' in r['cls']['infra'] else []))-{'-','OBS'})
Q=grp(lambda r:set(r['qa']) or {'NONE'})
T=grp(lambda r:{r['cls']['rtype']})
res={}
for name,G in [('rq1',G1),('rq1b',G1b),('rq2',B),('rq3',Q),('rq4',T)]:
    res[name]={k:(len(v),round(100*len(v)/N),reps(v)) for k,v in sorted(G.items(),key=lambda x:-len(x[1]))}
    print(name,res[name])
json.dump(res,open('/tmp/tables.json','w'))
print('exclusive gw-only',sum(1 for r in inc if r['ref']=={'GWH'}))
