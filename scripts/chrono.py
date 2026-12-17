import json,collections
import matplotlib; matplotlib.use('Agg'); import matplotlib.pyplot as plt
inc=[r for r in json.load(open('/mnt/project-files/sms/raw/screen_pool.json')) if r['screen']=='include']
def q(d): y,m=int(d[:4]),int(d[5:7]); return f"{y} Q{(m-1)//3+1}"
Q=[f"{y} Q{i}" for y in (2025,2026) for i in (1,2,3,4)]
def ptype(p): return {'article':'Journal article','conference-paper':'Conference paper','preprint':'Preprint'}[p['type']]
def venue(p):
    s=(p.get('src') or '')+' '+(p.get('publisher') or '')
    if p['type']=='preprint': return 'arXiv / TechRxiv'
    if 'IEEE' in s or 'Institute of Electrical' in s: return 'IEEE'
    if 'Association for Computing' in s or 'ACM' in s: return 'ACM'
    if any(k in s for k in ['Elsevier','Multidisciplinary Digital','SAGE','CEUR','Universal Computer','Springer']): return 'Elsevier / MDPI / SAGE / CEUR / JUCS'
    return 'Other journals and proceedings'
for r in inc: r['pub']['quarter']=q(r['pub']['date']); r['pub']['ptype']=ptype(r['pub']); r['pub']['venue']=venue(r['pub'])
T=['Journal article','Conference paper','Preprint']; V=['arXiv / TechRxiv','IEEE','ACM','Elsevier / MDPI / SAGE / CEUR / JUCS','Other journals and proceedings']
ct=collections.Counter((r['pub']['quarter'],r['pub']['ptype']) for r in inc); cv=collections.Counter((r['pub']['quarter'],r['pub']['venue']) for r in inc)
print({t:sum(ct[(x,t)] for x in Q) for t in T}); print({v:sum(cv[(x,v)] for x in Q) for v in V}); print({x:sum(ct[(x,t)] for t in T) for x in Q})
print('unk venue C085,C184,C270,C327,C331:',[ (r['id'],r['pub']['venue']) for r in inc if r['id'] in ('C085','C184','C270','C327','C331')])
fig,axs=plt.subplots(1,2,figsize=(7.2,2.5),sharey=True)
pal1=['#2b6cb0','#c05621','#718096']; pal2=['#718096','#2b6cb0','#38a169','#805ad5','#d69e2e']
for ax,cats,C,pal,title in [(axs[0],T,ct,pal1,'(a) by publication type'),(axs[1],V,cv,pal2,'(b) by venue')]:
    bottom=[0]*len(Q)
    for k,cat in enumerate(cats):
        vals=[C[(x,cat)] for x in Q]
        ax.bar(range(len(Q)),vals,bottom=bottom,color=pal[k],label=cat,width=.7,edgecolor='white',lw=.4)
        bottom=[b+v for b,v in zip(bottom,vals)]
    for i,b in enumerate(bottom):
        if b: ax.text(i,b+.3,str(b),ha='center',fontsize=6.5)
    ax.set_xticks(range(len(Q))); ax.set_xticklabels([x.replace(' ','\n') for x in Q],fontsize=6.5)
    ax.set_title(title,fontsize=8); ax.legend(fontsize=5.8,frameon=False,loc='upper left')
    for s in ['top','right']: ax.spines[s].set_visible(False)
    ax.tick_params(axis='y',labelsize=6.5)
axs[0].set_ylabel('Studies',fontsize=7); plt.tight_layout()
O='/mnt/project-files/sms/paper/figures/'; plt.savefig(O+'chrono.pdf'); plt.savefig(O+'chrono.png',dpi=160)
