import openpyxl,csv
ws=openpyxl.load_workbook('raw/FC16_horizontal.xlsx',data_only=True).active
for r in ws.iter_rows(min_row=1,max_row=3,values_only=True): print(r)
R=[['state','pop_2023_24_mn','gsdp_comparable_2023_24_cr']]
S={r['state'] for r in csv.DictReader(open('data/fc15_shares.csv'))}
for r in ws.iter_rows(min_row=3,values_only=True):
    if r[0] and r[0].strip() in S: R.append([r[0].strip(),r[7],r[13]])
print(len(R)-1,R[1:4]); csv.writer(open('data/gsdp_pop.csv','w',newline='')).writerows(R)
