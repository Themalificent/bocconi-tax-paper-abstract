"""All numbers quoted in abstract.md. Run from the project folder: <python with numpy,pandas> code/analysis.py > data/results.txt"""
import numpy as np,pandas as pd
rng=np.random.default_rng(20261214)
fc=pd.read_csv('data/fc15_shares.csv').set_index('state'); g=pd.read_csv('data/gsdp_pop.csv').set_index('state')
al=pd.read_csv('data/alignment.csv'); A26=al[al.year=='2025-26'].set_index('state').aligned
itr=pd.read_csv('data/itr1_state_band.csv')
print('== A. Who pays, who gains')
i=itr[(itr.assessment_year==2024)&itr.state.isin(fc.index)].set_index('state')
d=pd.DataFrame({'pay':fc.fc15_share_pct})
d['gain']=(i['7.5-10L']+i['10-12L']); print('filers 7.5-12 lakh, AY2024-25, 28 states:',int(d.gain.sum())); d.gain*=100/d.gain.sum()
d['gain_5_12']=(i['5-7.5L']+i['7.5-10L']+i['10-12L']); d.gain_5_12*=100/d.gain_5_12.sum()
d['gsdp']=g.gsdp_comparable_2023_24_cr; d['pci']=d.gsdp/g.pop_2023_24_mn/1e1  # Rs thousand: cr*1e7/(mn*1e6)=10*Rs -> /1000
d['pci']=d.gsdp*10/g.pop_2023_24_mn
# states' part of the cost: shareable share of income tax in RE 2025-26 x 41%
pool=497487.17/.41; sh=pool/1312000; loss=100000*sh*.41
print(f'shareable part of income tax RE2025-26 {sh:.3f}; states part of Rs 1 lakh crore = {loss:,.0f} crore')
d['loss_cr']=d.pay/100*loss; d['loss_pct_gsdp']=100*d.loss_cr/d.gsdp; d['loss_per_filer']=d.loss_cr*1e7/(i['7.5-10L']+i['10-12L'])
d['ratio']=d.gain/d.pay
print(d.sort_values('ratio').round(3).to_string())
print('corr(pay,gain)',round(d.pay.corr(d.gain),2),'| corr(loss %GSDP, gain/pay)',round(d.loss_pct_gsdp.corr(d.ratio,method='spearman'),2),'| corr(pci,ratio) spearman',round(d.pci.corr(d.ratio,method='spearman'),2))
print('dissimilarity index',round(.5*(d.pay-d.gain).abs().sum(),1))
p=d.sort_values('pci'); lo=p.index[:9]; hi=p.index[-9:]
for n,s in (('poorest 9',lo),('richest 9',hi)): print(n,list(s),'pay',round(d.pay[s].sum(),1),'gain',round(d.gain[s].sum(),1),'gain5-12',round(d.gain_5_12[s].sum(),1))
for yr in (2020,2021,2022,2023):
    j=itr[(itr.assessment_year==yr)&itr.state.isin(fc.index)].set_index('state'); q=j['7.5-10L']+j['10-12L']; print('AY',yr,'gain share poorest9',round(100*q[lo].sum()/q.sum(),1),'richest9',round(100*q[hi].sum()/q.sum(),1))
d.round(4).to_csv('data/exposure.csv')

def twfe(df,y,x,c='state',t='year',B=4999):
    """two-way FE OLS; state-clustered t; Rademacher wild cluster bootstrap p with the null imposed; permutation p over states"""
    df=df.dropna(subset=[y]+x).copy(); G=df[c].astype('category').cat.codes.values
    D=np.column_stack([pd.get_dummies(df[c]).values.astype(float),pd.get_dummies(df[t]).values[:,1:].astype(float)])
    M=lambda v:v-D@np.linalg.lstsq(D,v,rcond=None)[0]
    Y=M(df[y].values.astype(float)); X=M(df[x].values.astype(float)); ng=G.max()+1; n,k=len(Y),D.shape[1]+len(x)
    def fit(Y,X):
        XX=np.linalg.inv(X.T@X); b=XX@X.T@Y; e=Y-X@b; S=np.zeros((ng,X.shape[1])); np.add.at(S,G,X*e[:,None])
        V=XX@(S.T@S)@XX*ng/(ng-1)*(n-1)/(n-k); return b,np.sqrt(np.diag(V))
    b,se=fit(Y,X); out=[]
    for j in range(len(x)):
        o=[i for i in range(len(x)) if i!=j]; Xr=X[:,o]; br=np.linalg.lstsq(Xr,Y,rcond=None)[0] if o else None
        f=Xr@br if o else 0*Y; e=Y-f; t0=abs(b[j]/se[j]); c_=0
        for _ in range(B):
            w=rng.choice([-1.,1.],ng)[G]; bb,ss=fit(M(f+e*w),X); c_+=abs(bb[j]/ss[j])>=t0
        out.append((x[j],round(b[j],3),round(se[j],3),f'CI95 [{b[j]-2.05*se[j]:.3f},{b[j]+2.05*se[j]:.3f}]','wild p',round(c_/max(B,1),3)))
    return out,n,ng
print('\n== B. SASCI non-formula releases')
P=pd.read_csv('data/sasci_state_year_part.csv'); T=pd.read_csv('data/sasci_state_year.csv')
FORM={('2022-23','I'),('2022-23','II'),('2023-24','I'),('2024-25','I'),('2024-25','IX'),('2025-26','I'),('2025-26','III')}|{(y,q) for y in('2020-21','2021-22') for q in('I','II')}
CAPEX={('2024-25','XII'),('2025-26','IV')}
P['k']=list(zip(P.year,P.part)); f=P[P.k.isin(FORM)].groupby(['state','year']).released_cr.sum(); cx=P[P.k.isin(CAPEX)].groupby(['state','year']).released_cr.sum()
T=T[T.state.isin(fc.index)].set_index(['state','year']); T['nonf']=(T.released_cr-f.reindex(T.index).fillna(0)).clip(lower=0); T['nonf_xcapex']=T.nonf-cx.reindex(T.index).fillna(0)
T=T.reset_index().merge(al[['state','year','aligned']],on=['state','year']); T['al26']=T.state.map(A26); T['fc']=T.state.map(fc.fc15_share_pct)
for v in('nonf','nonf_xcapex'):
    T[v+'_lq']=T[v]/T.groupby('year')[v].transform('sum')*100/T.fc     # 1 = share of non-formula money equal to Finance Commission share
T['nonf_gsdp']=T.nonf/T.state.map(g.gsdp_comparable_2023_24_cr)*100
T['asinh']=np.arcsinh(T.nonf)
a=T.groupby('year').agg(total=('released_cr','sum'),nonf=('nonf','sum')); a['nonf_share']=100*a.nonf/a.total; print(a.round(1))
w=T.assign(n=T.nonf,h=T.fc).groupby(['year','al26'])[['nonf','nonf_xcapex','fc','released_cr']].sum()
for v in('nonf','nonf_xcapex'): print(v,'share of non-formula money going to the 19 states aligned in 2025-26 (their FC share is',round(T[T.year=='2025-26'].groupby('al26').fc.sum()[1],1),'%):',{y:round(100*w.loc[(y,1),v]/w.loc[y][v].sum(),1) for y in sorted(T.year.unique())})
T.to_csv('data/panel_sasci.csv',index=False)
print('\n== C. Samagra Shiksha release ratio (central share released / approved)')
s=pd.read_csv('data/samagra_state_year.csv'); s['ratio']=s.central_share_released_lakh/s.central_share_approved_lakh; 
m=(s.state=='Tamil Nadu')&(s.year=='2025-26'); s.loc[m,'ratio']=(s.central_share_released_lakh-36281)/s.central_share_approved_lakh  # arrears for 2024-25 paid in 2025-26 (LS Q.5783, note *)
s=s.merge(al[['state','year','aligned']],on=['state','year']); s['al26']=s.state.map(A26)
REF=['Kerala','Tamil Nadu','West Bengal']
print(s.pivot(index='state',columns='year',values='ratio').round(2).assign(al=A26).sort_values('al').to_string())
for nm,q in (('all',s),('without Kerala, Tamil Nadu, West Bengal',s[~s.state.isin(REF)])):
    print(nm,'simple mean by 2025-26 alignment'); print(q.pivot_table(index='al26',columns='year',values='ratio').round(3).to_string())
    z=q.groupby(['al26','year'])[['central_share_released_lakh','central_share_approved_lakh']].sum(); print(' pooled',(z.central_share_released_lakh/z.central_share_approved_lakh).unstack().round(3).to_string())
s.to_csv('data/panel_samagra.csv',index=False)
print('\n== D. Difference-in-differences, FY2025-26 vs earlier; exposure = loss in % of GSDP (standardised)')
ex=((d.loss_pct_gsdp-d.loss_pct_gsdp.mean())/d.loss_pct_gsdp.std()); hh=d.gain/d.pay; hh=(hh-hh.mean())/hh.std()
def reg(df,y,yrs,lab):
    q=df[df.year.isin(yrs)].copy(); q['post']=(q.year=='2025-26')*1.; q['e']=q.state.map(ex); q['AxP']=q.al26*q.post; q['ExP']=q.e*q.post; q['AxExP']=q.AxP*q.e
    print(lab,y,yrs[0],'-',yrs[-1]); 
    for X in(['AxP'],['AxP','ExP','AxExP']): r,n,G=twfe(q,y,X); print('   ',n,'obs',G,'states',*r)
Y=['2022-23','2023-24','2024-25','2025-26']
for v in('nonf_lq','nonf_xcapex_lq','asinh','nonf_gsdp'): reg(T,v,Y,'SASCI')
reg(s,'ratio',['2021-22']+Y,'Samagra all'); reg(s,'ratio',['2024-25','2025-26'],'Samagra all'); reg(s[~s.state.isin(REF)],'ratio',['2021-22']+Y,'Samagra without 3')
print('\n== E. Pre-trend / placebo: FY2024-25 vs earlier, before the tax cut')
def plac(df,y,yrs,lab):
    q=df[df.year.isin(yrs)].copy(); q['AxP24']=q.al26*(q.year=='2024-25'); r,n,G=twfe(q,y,['AxP24']); print(lab,y,n,*r)
plac(s,'ratio',['2021-22','2022-23','2023-24','2024-25'],'Samagra'); plac(s[~s.state.isin(REF)],'ratio',['2021-22','2022-23','2023-24','2024-25'],'Samagra without 3'); plac(T,'nonf_lq',['2022-23','2023-24','2024-25'],'SASCI')
