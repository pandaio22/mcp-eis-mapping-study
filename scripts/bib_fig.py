import json,re,collections,unicodedata
import matplotlib; matplotlib.use('Agg'); import matplotlib.pyplot as plt
P='/mnt/project-files/sms/raw/screen_pool.json'; OUT='/mnt/project-files/sms/paper/'
d=[r for r in json.load(open(P)) if r['screen']=='include']
def tex(s):
    s=s or ''
    for a,b in [('\\','\\textbackslash{}'),('&','\\&'),('%','\\%'),('$','\\$'),('#','\\#'),('_','\\_'),('{','\\{'),('}','\\}'),('~','\\~{}'),('^','\\^{}')]: s=s.replace(a,b)
    return s
fix={'C136':['Merlin Stein'],'C254':['{PrivyMCP authors}'],'C275':['{Flex Gateway authors}']}
with open(OUT+'primary.bib','w') as f:
    for r in sorted(d,key=lambda r:r['id']):
        au=r.get('authors') or fix.get(r['id']) or ['Anonymous']
        title=' '.join(r['title'].split())
        if title.isupper(): title=title.title()
        venue=r.get('venue') or ''
        if 'arxiv' in venue.lower() or 'arxiv' in (r.get('url') or ''): venue='arXiv preprint'
        f.write(f"@misc{{{r['id']},\n  author={{{' and '.join(tex(a) for a in au[:6])}{' and others' if len(au)>6 else ''}}},\n  title={{{{{tex(title)}}}}},\n  howpublished={{{tex(venue)}}},\n  year={{{r['year']}}},\n")
        if r.get('doi'): f.write(f"  doi={{{r['doi']}}},\n")
        elif r.get('url') and 'arxiv' in r['url']: f.write(f"  url={{{r['url']}}},\n")
        f.write("}\n\n")
# bubble chart: patterns x EIS components
pat_order=['GW','WR','ORCH','DOM','NAT','GEN','EVT']
pat_lab={'GW':'Gateway / proxy hub','WR':'Wrapper / adapter','ORCH':'Agent orchestration','DOM':'Domain-oriented facade','NAT':'Vendor-native endpoint','GEN':'Spec-driven generation','EVT':'Event-driven bridge'}
comp_order=['APIS','LEG','ERP','CRM','HR','FIN','ECOM','DB','DWH','DATA','DOCS','BPM','OT','HEALTH','IAM','POL','AUD','REG','APIM','BUS','K8S']
comp_lab={'APIS':'Enterprise APIs','LEG':'Legacy systems','ERP':'ERP','CRM':'CRM','HR':'HR / payroll','FIN':'Core banking / finance','ECOM':'E-commerce','DB':'Operational DB','DWH':'DWH / BI','DATA':'Data platform / spaces','DOCS':'Search / documents','BPM':'BPM / workflow','OT':'OT / MES / AAS','HEALTH':'Clinical systems (FHIR)','IAM':'IAM / IdP','POL':'Policy engine / DLP','AUD':'Audit / observability','REG':'Registry / catalogue','APIM':'API management','BUS':'Event bus / ESB','K8S':'Cloud runtime'}
M=collections.Counter()
for r in d:
    c=r['cls']; comps=set(c['backend'].split(';')+c['infra'].split(';'))-{'-'}
    comps|={'AUD'} if 'OBS' in c['infra'] else set()
    for p in c['patterns'].split(';'):
        for k in comps:
            if k in comp_lab: M[(p,k)]+=1
fig,ax=plt.subplots(figsize=(7.2,3.1))
for i,p in enumerate(pat_order):
    for j,k in enumerate(comp_order):
        v=M[(p,k)]
        if v: ax.scatter(j,i,s=34*v**0.72,color='#2b6cb0' if j<14 else '#c05621',alpha=.75,edgecolors='none'); ax.text(j,i,str(v),ha='center',va='center',fontsize=6,color='white' if v>3 else 'black')
ax.set_xticks(range(len(comp_order))); ax.set_xticklabels([comp_lab[k] for k in comp_order],rotation=55,ha='right',fontsize=6.5)
ax.set_yticks(range(len(pat_order))); ax.set_yticklabels([pat_lab[p] for p in pat_order],fontsize=7)
ax.axvline(13.5,color='grey',lw=.6,ls='--'); ax.text(6.5,len(pat_order)-0.35,'Exposed business systems (back-end)',ha='center',fontsize=7,color='#2b6cb0'); ax.text(17.5,len(pat_order)-0.35,'Enabling infrastructure',ha='center',fontsize=7,color='#c05621')
ax.set_ylim(-.6,len(pat_order)-.1); ax.invert_yaxis(); ax.set_xlim(-.6,len(comp_order)-.4)
for s in ax.spines.values(): s.set_visible(False)
ax.grid(alpha=.15); plt.tight_layout(); plt.savefig(OUT+'figures/bubble.pdf'); plt.savefig(OUT+'figures/bubble.png',dpi=160)
# research type x year + concerns bar
rt=collections.Counter((r['cls']['rtype'],r['year']) for r in d)
print(rt)
cc=collections.Counter(v for r in d for v in r['cls']['concerns'].split(';') if v!='-')
print(cc)
dep=collections.Counter(r['cls']['deployment'] for r in d); print(dep)
ven=collections.Counter(('arXiv' if 'arxiv' in (r.get('venue') or '').lower() or 'arxiv' in (r.get('url') or '') else 'IEEE/ACM/LNCS/MDPI/Elsevier' if re.search(r'IEEE|ACM|Lecture notes|Electronics|Journal of Industrial|Cluster|CEUR|Computer Fraud|Universal Computer|Applied Sciences',r.get('venue') or '') else 'other') for r in d); print(ven)
