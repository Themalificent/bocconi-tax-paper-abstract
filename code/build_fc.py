"""Finance Commission shares (FC15, Receipt Budget Annex 4A, RE 2025-26) -> data/fc15_shares.csv"""
import re,csv
t=open('raw/B26_annex4a.pdf.txt',encoding='utf-8').read()
S="Andhra Pradesh|Arunachal Pradesh|Assam|Bihar|Chhattisgarh|Goa|Gujarat|Haryana|Himachal Pradesh|Jharkhand|Karnataka|Kerala|Madhya Pradesh|Maharashtra|Manipur|Meghalaya|Mizoram|Nagaland|Odisha|Punjab|Rajasthan|Sikkim|Tamil Nadu|Telangana|Tripura|Uttar Pradesh|Uttarakhand|West Bengal"
rows=[]
for m in re.finditer(rf'({S})\s+([\d.]+)((?:\s+-?[\d.]+)+)',t):
    n=[float(x) for x in m[3].split()]; rows.append([m[1],float(m[2]),n[1],n[6],n[9]])
assert len(rows)==28; print(sum(r[1] for r in rows),sum(r[2] for r in rows),sum(r[4] for r in rows))
csv.writer(open('data/fc15_shares.csv','w',newline='')).writerows([['state','fc15_share_pct','income_tax_share_RE2526_cr','net_proceeds_RE2526_cr','devolution_RE2526_cr']]+rows)
