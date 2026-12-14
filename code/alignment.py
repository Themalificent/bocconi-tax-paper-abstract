"""Political alignment by state and fiscal year -> data/alignment.csv
aligned=1: the state government is led by or includes the Union ruling coalition (NDA) for most of the fiscal year (April-March).
Spells = periods of NDA state government. Sources: Wikipedia, 'National Democratic Alliance' (table of NDA governments, 'since' dates) and
'List of chief ministers of <state>' (spell ends), exact revisions in raw/wiki_*.txt."""
import csv,datetime as D
d=lambda s:D.date(*map(int,s.split('-')))
E='2026-03-31'; B='2019-04-01'
SP={'Andhra Pradesh':[('2024-06-12',E)],'Arunachal Pradesh':[(B,E)],'Assam':[(B,E)],
'Bihar':[(B,'2022-08-09'),('2024-01-28',E)],'Chhattisgarh':[('2023-12-13',E)],'Goa':[(B,E)],'Gujarat':[(B,E)],'Haryana':[(B,E)],
'Himachal Pradesh':[(B,'2022-12-11')],'Jharkhand':[],'Karnataka':[('2019-07-26','2023-05-20')],'Kerala':[],'Madhya Pradesh':[('2020-03-23',E)],
'Maharashtra':[('2022-06-30',E)],'Manipur':[(B,E)],'Meghalaya':[(B,E)],'Mizoram':[],'Nagaland':[(B,E)],'Odisha':[('2024-06-12',E)],'Punjab':[],
'Rajasthan':[('2023-12-15',E)],'Sikkim':[(B,E)],'Tamil Nadu':[(B,'2021-05-06')],'Telangana':[],'Tripura':[(B,E)],'Uttar Pradesh':[(B,E)],'Uttarakhand':[(B,E)],'West Bengal':[]}
NOTE={'Manipur':"President's rule 13.02.2025-04.02.2026 (governed by the Union): coded aligned; drop as robustness",
'Mizoram':'MNF government to 12.2023 had ties to the NDA in the region; coded unaligned; ZPM government since 12.2023 is not in the NDA'}
rows=[]
for s,sp in SP.items():
    for y in range(2020,2026):
        a,b=D.date(y,4,1),D.date(y+1,3,31)
        days=sum(max(0,(min(b,d(q))-max(a,d(p))).days+1) for p,q in sp)
        rows.append([s,f'{y}-{(y+1)%100:02d}',int(days>182),days,NOTE.get(s,'')])
csv.writer(open('data/alignment.csv','w',newline='')).writerows([['state','year','aligned','days_aligned','note']]+rows)
print({y:sum(r[2] for r in rows if r[1]==y) for y in sorted({r[1] for r in rows})}); print('unaligned 2025-26:',[r[0] for r in rows if r[1]=='2025-26' and not r[2]])
