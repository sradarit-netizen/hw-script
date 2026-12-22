"""STEP 1. crosstab (01), correlation + simple regression (06), multiple regression (07), dummy regression (08), curve estimation (09)."""
from common import *
from scipy import stats
import statsmodels.api as sm
from statsmodels.stats.outliers_influence import variance_inflation_factor as vif
out={}
# ---- 01 crosstab
CT={}
for i,a in enumerate(XA):
  for b in XA[i+1:]:
    t=pd.crosstab(df[a],df[b]); chi,p,dof,exp=stats.chi2_contingency(t.values,correction=False)
    n=t.values.sum(); V=float(np.sqrt(chi/(n*(min(t.shape)-1))))
    CT[a+'|'+b]=dict(p=float(p),chi=float(chi),df=int(dof),V=V,low=float((exp<5).mean()*100),minexp=float(exp.min()),r=[float(x) for x in t.index],c=[float(x) for x in t.columns],n=t.values.tolist())
out['CT']=CT
# ---- 06 corr / simple regression
NUM=Ys
R={};RHO={};PR={}
for a in NUM:
  for b in NUM:
    if a==b: R[a+'|'+b]=[1.0,0.0,1.0]; continue
    s=df[[a,b]].dropna(); r,p=stats.pearsonr(s[a],s[b]); rho,_=stats.spearmanr(s[a],s[b])
    R[a+'|'+b]=[float(r),float(p),float(rho)]
out['R']=R
SR={}
for x in NUM:
  for y in NUM:
    if x==y: continue
    s=df[[x,y]].dropna(); l=stats.linregress(s[x],s[y])
    SR[x+'|'+y]=dict(a=float(l.intercept),b=float(l.slope),r2=float(l.rvalue**2),p=float(l.pvalue),se=float(l.stderr),n=int(len(s)))
out['SR']=SR
# ---- 07 multiple regression
MR={}
for y in TASTES:
  xs=[t for t in TASTES if t!=y]; d=df[[y]+xs].dropna()
  X=sm.add_constant(d[xs]); f=sm.OLS(d[y],X).fit()
  sd=d.std()
  rows=[]
  for k,x in enumerate(xs):
    rows.append(dict(x=x,B=float(f.params[x]),se=float(f.bse[x]),beta=float(f.params[x]*sd[x]/sd[y]),t=float(f.tvalues[x]),p=float(f.pvalues[x]),vif=float(vif(X.values,k+1))))
  order=sorted(xs,key=lambda x:-abs(d[[x,y]].corr().iloc[0,1]));prog=[]
  for k in range(1,len(order)+1):
    ff=sm.OLS(d[y],sm.add_constant(d[order[:k]])).fit();prog.append([order[k-1],float(ff.rsquared)])
  MR[y]=dict(xs=xs,rows=rows,const=float(f.params['const']),r2=float(f.rsquared),adj=float(f.rsquared_adj),F=float(f.fvalue),pF=float(f.f_pvalue),df1=int(f.df_model),df2=int(f.df_resid),n=int(len(d)),prog=prog)
out['MR']=MR
# ---- 08 dummy
DM={}
CATD=['Education','Field_group','GroupSize','ExhibitsYear','TimeAtExhibit']
SC6=['Appeal']+TASTES
for x in CATD:
  levs=sorted(df[x].unique())
  for y in SC6:
    for ref in levs:
      d=df[[x,y,'Q1_Visited']].dropna().copy()
      cols=[]
      for l in levs:
        if l==ref: continue
        d[f'd{int(l)}']=(d[x]==l).astype(float);cols.append(f'd{int(l)}')
      X=sm.add_constant(d[cols+['Q1_Visited']]);f=sm.OLS(d[y],X).fit()
      rows=[dict(l=float(l),B=float(f.params[f'd{int(l)}']),se=float(f.bse[f'd{int(l)}']),t=float(f.tvalues[f'd{int(l)}']),p=float(f.pvalues[f'd{int(l)}']),n=int((d[x]==l).sum())) for l in levs if l!=ref]
      DM[f'{x}|{y}|{int(ref)}']=dict(rows=rows,vis=dict(B=float(f.params['Q1_Visited']),se=float(f.bse['Q1_Visited']),t=float(f.tvalues['Q1_Visited']),p=float(f.pvalues['Q1_Visited'])),const=float(f.params['const']),r2=float(f.rsquared),F=float(f.fvalue),pF=float(f.f_pvalue),df1=int(f.df_model),df2=int(f.df_resid),refn=int((d[x]==ref).sum()))
out['DM']=DM
# ---- 09 curve estimation
CV={}
for x in ['Q18_sec']+SC6:
  for y in SC6:
    if x==y: continue
    d=df[[x,y]].dropna();X=d[x].values.astype(float);Y=d[y].values
    res={}
    for nm,fe in [('linear',lambda X:np.c_[X]),('quadratic',lambda X:np.c_[X,X**2]),('cubic',lambda X:np.c_[X,X**2,X**3]),('log',lambda X:np.c_[np.log(X)])]:
      if nm=='log':
        if (X<=0).any(): continue      # SPSS does not compute the logarithmic model when X has a 0
        Xx,Yy=X,Y
      else: Xx,Yy=X,Y
      ff=sm.OLS(Yy,sm.add_constant(fe(Xx))).fit()
      res[nm]=dict(r2=float(ff.rsquared),F=float(ff.fvalue),p=float(ff.f_pvalue),co=[float(c) for c in ff.params],n=int(len(Yy)))
    CV[x+'|'+y]=res
out['CV']=CV
json.dump(out,open('out/part1.json','w'))
