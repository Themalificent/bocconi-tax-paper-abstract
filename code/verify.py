"""Independent recomputation (plain Python, no pandas) of each number used in abstract.md; output data/results_verify.txt"""
import csv
R=lambda f:list(csv.DictReader(open('data/'+f)))
fc={r['state']:float(r['fc15_share_pct']) for r in R('fc15_shares.csv')}; inc={r['state']:float(r['income_tax_share_RE2526_cr']) for r in R('fc15_shares.csv')}
g={r['state']:(float(r['gsdp_comparable_2023_24_cr']),float(r['pop_2023_24_mn'])) for r in R('gsdp_pop.csv')}
b={r['state']:int(r['7.5-10L'])+int(r['10-12L']) for r in R('itr1_state_band.csv') if r['assessment_year']=='2024' and r['state'] in fc}
o=sorted(fc,key=lambda s:g[s][0]/g[s][1]); lo,hi=o[:9],o[-9:]; tot=sum(b.values())
L=100000*sum(inc.values())/1312000; print('states part of 1 lakh crore (states income-tax share / total income tax, RE 2025-26):',round(L),'crore')
for n,q in(('poorest 9',lo),('richest 9',hi)): print(n,'cost %',round(sum(fc[s] for s in q),1),'filers %',round(100*sum(b[s] for s in q)/tot,1),'cost % of GSDP',round(L*sum(fc[s] for s in q)/sum(g[s][0] for s in q),3))
print('ratio',round((sum(fc[s] for s in lo)/sum(g[s][0] for s in lo))/(sum(fc[s] for s in hi)/sum(g[s][0] for s in hi)),2))
al={r['state'] for r in R('alignment.csv') if r['year']=='2025-26' and r['aligned']=='1'}; print('aligned 2025-26:',len(al),'same set 2024-25:',al=={r['state'] for r in R('alignment.csv') if r['year']=='2024-25' and r['aligned']=='1'})
P=R('sasci_state_year_part.csv'); v=lambda pred:(lambda x:100*sum(a for s,a in x if s in al)/sum(a for s,a in x))([(r['state'],float(r['released_cr'] or 0)) for r in P if r['year']=='2025-26' and r['state'] in fc and pred(r['part'])])
print('aligned FC share',round(sum(fc[s] for s in al),1),'| non-formula',round(v(lambda p:p not in('I','III')),1),'| Part-I',round(v(lambda p:p=='I'),1),'| Part-III',round(v(lambda p:p=='III'),1),'| all',round(v(lambda p:1),1),'| non-formula excl. capex incentive',round(v(lambda p:p not in('I','III','IV')),1))
S={(r['state'],r['year']):(float(r['central_share_approved_lakh']),float(r['central_share_released_lakh'])) for r in R('samagra_state_year.csv')}; T=['Kerala','Tamil Nadu','West Bengal']
print('three states 2024-25 approved crore',round(sum(S[(s,'2024-25')][0] for s in T)/100),'released',sum(S[(s,'2024-25')][1] for s in T),'| any other state with zero release:',[k for k in S if S[k][1]==0 and k[0] not in T])
pi={r['state']:float(r['released_cr'])/fc[r['state']] for r in P if r['year']=='2025-26' and r['part']=='I' and r['state'] in fc}; print('Part-I 2025-26 per FC point:',[(s,round(x)) for s,x in sorted(pi.items(),key=lambda t:t[1])])
