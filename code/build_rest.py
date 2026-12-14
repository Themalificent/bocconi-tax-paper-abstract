"""ITR-1 by state and income band (LS Q.3623), Samagra Shiksha approved/released (LS Q.5783, RS Q.2747), total CSS releases (LS Q.142)"""
import sys,re,csv; sys.path.insert(0,'code')
from docx import walk
S=[r['state'] for r in csv.DictReader(open('data/fc15_shares.csv'))]
key=lambda s:re.sub(r'[^a-z]','',s.lower().replace('&','and').replace('orissa','odisha').replace('chattisgarh','chhattisgarh'))
K={key(s):s for s in S}
num=lambda s: float(re.sub(r'[^0-9.]','',s) or 0)
W=lambda f,r: csv.writer(open(f,'w',newline='')).writerows(r)
# ITR
out=[]
for k,v in walk('raw/LS_AU3623_31Zrgg.docx'):
    if k=='P': continue
    for r in v:
        c=[x for x in r]
        if len(c)>=12 and re.fullmatch(r'20\d\d',c[1]): out.append([int(c[1]),K.get(key(c[2]),c[2].title())]+[int(num(x)) for x in c[3:12]])
        elif 'Total' in ' '.join(c[:3]): print('ITR printed total',c[-9:][0],'| sum',sum(o[2] for o in out if o[0]==out[-1][0]) if out else None)
H=['assessment_year','state','itr1_total','le_2.5L','2.5-5L','5-7.5L','7.5-10L','10-12L','12-15L','15-25L','25-50L']
W('data/itr1_state_band.csv',[H]+out); print('ITR rows',len(out),{y:sum(1 for o in out if o[0]==y and o[1] in S) for y in (2020,2021,2022,2023)})
# Samagra
sam={}
for k,v in walk('raw/LS_AU5783_XBHvUl.docx'):
    if k=='T':
        for r in v:
            c=r
            if len(c)>=12 and key(c[1]) in K:
                for i,y in enumerate(['2021-22','2022-23','2023-24','2024-25','2025-26']): sam[(K[key(c[1])],y)]=[num(c[2+2*i]),num(c[3+2*i]),'LS5783']
prov={k:list(v) for k,v in sam.items() if k[1]=='2025-26'}
t=re.sub(r'\r','',open('raw/RS_AU2747_yShglW.pdf.txt',encoding='utf-8').read()); n=0
for m in re.finditer(r'^\s*\d+\s+([A-Z][A-Za-z.& ]+?)\s{2,}([\d.]+)\s+([\d.]+)\s+([\d.]+)\s+([\d.]+)\s*$',t,re.M):
    s=K.get(key(m[1]))
    if s:
        n+=1; a=[float(m[i]) for i in (2,3,4,5)]
        if abs(a[1]-sam[(s,'2024-25')][1])>1: print('2024-25 release differs',s,a[1],sam[(s,'2024-25')])
        sam[(s,'2024-25')]=[a[0],a[1],'RS2747']; sam[(s,'2025-26')]=[a[2],a[3],'RS2747']
print('RS2747 states',n)
W('data/samagra_state_year.csv',[['state','year','central_share_approved_lakh','central_share_released_lakh','source']]+[[s,y]+v for (s,y),v in sorted(sam.items())])
W('data/samagra_2025-26_as_of_2026-03-27.csv',[['state','approved_lakh','released_lakh']]+[[s]+v[:2] for (s,y),v in prov.items()])
# total CSS
css=[];first=True
for k,v in walk('raw/LS_AU142_6FgksB.docx'):
    if k=='T' and first and len(v)>20:
        first=False
        for r in v:
            s=K.get(key(r[0]))
            if s: css+= [[s,y,num(x)] for y,x in zip(['2020-21','2021-22','2022-23','2023-24','2024-25'],r[-5:])]
W('data/css_total_state_year.csv',[['state','year','css_released_cr']]+css); print('CSS rows',len(css))
