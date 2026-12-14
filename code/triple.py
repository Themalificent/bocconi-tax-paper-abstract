"""How stable is the triple-difference term? Output data/results_triple.txt. Reuses twfe() from analysis.py."""
import re,numpy as np,pandas as pd
src=open('code/analysis.py').read(); exec(re.search(r'def twfe.*?return out,n,ng',src,re.S)[0])
rng=np.random.default_rng(7)
d=pd.read_csv('data/exposure.csv').set_index('state'); s=pd.read_csv('data/panel_samagra.csv'); T=pd.read_csv('data/panel_sasci.csv'); R=['Kerala','Tamil Nadu','West Bengal']
def go(df,y,yrs,drop,lab):
    q=df[df.year.isin(yrs)&~df.state.isin(drop)].copy(); e=d.loss_pct_gsdp.drop(drop); e=(e-e.mean())/e.std(); q['e']=q.state.map(e); q['post']=1.*(q.year==yrs[-1])
    q['AxP']=q.al26*q.post; q['ExP']=q.e*q.post; q['AxExP']=q.AxP*q.e
    r,n,G=twfe(q,y,['AxP','ExP','AxExP'],B=1999); print(f'{lab:48s} n={n} states={G} triple term {r[2][1]} {r[2][3]} wild p {r[2][5]}')
Y=['2021-22','2022-23','2023-24','2024-25','2025-26']; A=['Arunachal Pradesh']; M=['Mizoram']
go(s,'ratio',Y,[],'school funds, all 28'); go(s,'ratio',Y,R,'school funds, without the three'); go(s,'ratio',Y,R+M,'  also without Mizoram'); go(s,'ratio',Y,R+A,'  also without Arunachal'); go(s,'ratio',Y,R+A+M,'  also without both')
go(s,'ratio',Y[:-1],[],'PLACEBO 2024-25, all'); go(s,'ratio',Y[:-1],R,'PLACEBO 2024-25, without the three')
for v in('nonf_lq','nonf_gsdp'): go(T,v,Y[1:],[],'loans '+v); go(T,v,Y[1:],M,'loans '+v+' without Mizoram'); go(T,v,Y[1:],A+M,'loans '+v+' without both')
for x in d.index.difference(R):
    q=s[~s.state.isin(R+[x])].copy(); q['AxP']=q.al26*(q.year=='2025-26'); r,_,_=twfe(q,'ratio',['AxP'],B=0); print('double diff school funds without',x,r[0][1],end='; ')
