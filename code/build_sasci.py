"""LS Q.4865 (23.03.2026) annexures -> data/sasci_state_year.csv, data/sasci_state_year_part.csv"""
import sys,re,csv; sys.path.insert(0,'code')
from docx import walk
num=lambda s: float(re.sub(r'[^0-9.\-]','',s) or 0) if s not in('NA','') else None
NM={'Orissa':'Odisha','Jammu & Kashmir':'Jammu and Kashmir'}
tot=[];part=[];year=None
its=list(walk('raw/LS_AU4865_E0AyGT.docx'))
chk=[]
for k,v in its:
    if k=='P':
        m=re.search(r'Details of projects approved under Scheme.*?(20\d\d-\d\d)',v,re.I)
        if m: year=m[1]
        continue
    h=' '.join(v[0])
    if 'S. No.' in h:
        for r in v[1:]:
            (tot if r[0] else []).append([year,NM.get(r[1],r[1]),r[2],num(r[3]),num(r[4])])
        s=sum(t[4] or 0 for t in tot if t[0]==year); chk.append((year,'total released',round(s,2),num(v[-1][4])))
    elif re.search(r'Part-',h):
        ps=re.findall(r'(20\d\d-\d\d)\*?\s*\(Part-([IVX]+)\)',h); assert ps,h
        for r in v[2:]:
            if not r[0]: 
                for i,(y,p) in enumerate(ps): chk.append((y,p,round(sum(x[4] or 0 for x in part if x[0]==y and x[2]==p),2),num(r[3+2*i])))
                continue
            for i,(y,p) in enumerate(ps): part.append([y,NM.get(r[1],r[1]),p,num(r[2+2*i]),num(r[3+2*i])])
for c in chk: print(*c,'' if abs(c[2]-c[3])<0.6 else '  <-- printed total differs')
csv.writer(open('data/sasci_state_year.csv','w',newline='')).writerows([['year','state','projects','approved_cr','released_cr']]+tot)
csv.writer(open('data/sasci_state_year_part.csv','w',newline='')).writerows([['year','state','part','projects','released_cr']]+part)
