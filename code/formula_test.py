import csv,statistics as st
fc={r['state']:float(r['fc15_share_pct']) for r in csv.DictReader(open('data/fc15_shares.csv'))}
d={}
for r in csv.DictReader(open('data/sasci_state_year_part.csv')):
    if r['state'] in fc and r['released_cr']: d.setdefault((r['year'],r['part']),{})[r['state']]=float(r['released_cr'])
for k in d:
    v={s:x for s,x in d[k].items() if x>0}
    if len(v)<2: print(k,len(v)); continue
    ra=sorted(v[s]/fc[s] for s in v); md=st.median(ra); a=[fc[s] for s in fc]; b=[d[k].get(s,0) for s in fc]
    print(*k,'recipients',len(v),'sum',round(sum(v.values())),'corr with FC share',round(st.correlation(a,b),2),'| share of recipients within 5% of median ratio',round(sum(abs(x/md-1)<.05 for x in ra)/len(ra),2))
