"""Robustness of the two descriptive facts. Run after analysis.py; output data/results_robust.txt"""
import numpy as np,pandas as pd
d=pd.read_csv('data/exposure.csv').set_index('state'); itr=pd.read_csv('data/itr1_state_band.csv'); g=pd.read_csv('data/gsdp_pop.csv').set_index('state')
i=itr[(itr.assessment_year==2024)&itr.state.isin(d.index)].set_index('state'); p=d.sort_values('pci').index
B={'7.5-12':['7.5-10L','10-12L'],'5-12':['5-7.5L','7.5-10L','10-12L'],'above 7.5':['7.5-10L','10-12L','12-15L','15-25L','25-50L'],'all ITR-1':['itr1_total']}
for n,c in B.items():
    q=i[c].sum(axis=1); q=100*q/q.sum(); print(n,'band: poorest 9',round(q[p[:9]].sum(),1),'richest 9',round(q[p[-9:]].sum(),1),'| dissimilarity',round(.5*(q-d.pay).abs().sum(),1))
print('cost share poorest 9',round(d.pay[p[:9]].sum(),1),'richest 9',round(d.pay[p[-9:]].sum(),1))
for k in(7,10,14): q=d.gain; print('cut',k,': pay/gain poorest',round(d.pay[p[:k]].sum(),1),round(q[p[:k]].sum(),1),'richest',round(d.pay[p[-k:]].sum(),1),round(q[p[-k:]].sum(),1))
pop=g.pop_2023_24_mn; pop=100*pop/pop.sum(); print('population share poorest 9',round(pop[p[:9]].sum(),1),'richest 9',round(pop[p[-9:]].sum(),1)); ys=100*d.gsdp/d.gsdp.sum(); print('GSDP share',round(ys[p[:9]].sum(),1),round(ys[p[-9:]].sum(),1))
print('state cost as % of GSDP: poorest 9',round(100*d.loss_cr[p[:9]].sum()/d.gsdp[p[:9]].sum(),3),'richest 9',round(100*d.loss_cr[p[-9:]].sum()/d.gsdp[p[-9:]].sum(),3))
T=pd.read_csv('data/panel_sasci.csv'); t=T[T.year=='2025-26']
print('SASCI 2025-26: aligned share of non-formula',round(100*t[t.al26==1].nonf.sum()/t.nonf.sum(),2),'of FC share',round(t[t.al26==1].fc.sum(),2))
for yr in sorted(T.year.unique()):
    t=T[T.year==yr]; print(yr,'non-formula: aligned share',round(100*t[t.al26==1].nonf.sum()/t.nonf.sum(),1),'| excl. Manipur',round(100*t[(t.al26==1)&(t.state!='Manipur')].nonf.sum()/t[t.state!='Manipur'].nonf.sum(),1),'| time-varying alignment: money',round(100*t[t.aligned==1].nonf.sum()/t.nonf.sum(),1),'FC share',round(t[t.aligned==1].fc.sum(),1))
t=T[T.year=='2025-26'].copy(); t['k']=t.nonf/t.fc; print(t.sort_values('k')[['state','al26','nonf','fc','k']].round(1).to_string(index=False))
s=pd.read_csv('data/panel_samagra.csv'); R=['Kerala','Tamil Nadu','West Bengal']
z=s.assign(grp=np.where(s.state.isin(R),'three',np.where(s.al26==1,'aligned19','other6'))).groupby(['grp','year'])[['central_share_released_lakh','central_share_approved_lakh']].sum()/100
print((z.central_share_released_lakh/z.central_share_approved_lakh).unstack().round(3).to_string()); print(z.unstack().round(0).to_string())
print(s.assign(grp=np.where(s.state.isin(R),'three',np.where(s.al26==1,'aligned19','other6'))).pivot_table(index='grp',columns='year',values='ratio').round(3).to_string())
