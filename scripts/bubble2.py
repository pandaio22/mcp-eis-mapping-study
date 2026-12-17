import json,collections
import matplotlib; matplotlib.use('Agg'); import matplotlib.pyplot as plt
inc=[r for r in json.load(open('/mnt/project-files/sms/raw/screen_pool.json')) if r['screen']=='include']
def ex(r):
    c=r['cls']
    if 'GW' in c['patterns'].split(';') or c['deployment']=='GWH': return 'GWH'
    return {'LOC':'LOC','SLS':'SLS','REM':'REM'}.get(c['deployment'],'NONE')
rows=['GWH','REM','LOC','SLS','NONE']; rl={'GWH':'Gateway hub','REM':'Team remote service','LOC':'Local stdio','SLS':'Edge / serverless','NONE':'Not stated'}
cols=['MSG','MS','SLS','DATA','APIGW','BPM','X_IAM','X_GOV','X_OPS']
cl={'MSG':'Messaging','MS':'Microservice','SLS':'Serverless','DATA':'Data\nmanagement','APIGW':'API\ngateways','BPM':'Business process\nmanagement','X_IAM':'Identity and\naccess','X_GOV':'API management\nand governance','X_OPS':'Operations and\nlifecycle'}
M=collections.Counter((ex(r),l) for r in inc for l in r['layers'])
fig,ax=plt.subplots(figsize=(7.2,3.0))
for i,p in enumerate(rows):
    for j,k in enumerate(cols):
        v=M[(p,k)]
        if v:
            ax.scatter(j,i,s=34*v**0.72,color='#2b6cb0' if j<6 else '#c05621',alpha=.75,edgecolors='none')
            ax.text(j,i,str(v),ha='center',va='center',fontsize=6.5,color='white' if v>3 else 'black')
ax.set_xticks(range(len(cols))); ax.set_xticklabels([cl[k] for k in cols],fontsize=6.2,rotation=30,ha='right')
ax.set_yticks(range(len(rows))); ax.set_yticklabels([rl[p] for p in rows],fontsize=7)
ax.axvline(5.5,color='grey',lw=.6,ls='--')
ax.text(2.5,-0.85,'Technology-stack layers',ha='center',fontsize=7,color='#2b6cb0'); ax.text(7,-0.85,'Cross-cutting architectural changes',ha='center',fontsize=7,color='#c05621')
ax.set_ylim(len(rows)-.5,-1.2); ax.set_xlim(-.6,len(cols)-.4)
for s in ax.spines.values(): s.set_visible(False)
ax.grid(alpha=.15); plt.tight_layout()
O='/mnt/project-files/sms/paper/figures/'; plt.savefig(O+'bubble.pdf'); plt.savefig(O+'bubble.png',dpi=160)
