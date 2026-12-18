"""STEP 3. CFA (11, all five groups) + SEM (12, path model). Python stand-in for AMOS (semopy, same maths).
EDIT the model in config.py (GROUPS, SEM_GROUPS, SEM_PATHS). Replace these numbers with your own AMOS output before submitting."""
from common import *
from semopy import Model,calc_stats
names=list(GROUPS)
def spec(groups): return '\n'.join(f"{g} =~ "+' + '.join(GROUPS[g]) for g in groups)
def fit(desc,data): m=Model(desc);m.fit(data);return m
def srmr(mod,data,vars_):
    S=np.cov(data[vars_].values,rowvar=False);Sg=np.array(mod.calc_sigma()[0]);nm=list(mod.vars['observed'])
    Sg=Sg[np.ix_([nm.index(v) for v in vars_],[nm.index(v) for v in vars_])]
    sd=np.sqrt(np.diag(S));Rs=S/np.outer(sd,sd);Rm=Sg/np.outer(np.sqrt(np.diag(Sg)),np.sqrt(np.diag(Sg)))
    return float(np.sqrt(((Rs-Rm)[np.tril_indices(len(vars_))]**2).mean()))
d=df[E].dropna();out={}
# ---- CFA: every group is a latent factor
mod=fit(spec(names),d);st=calc_stats(mod).T['Value'];ins=mod.inspect(std_est=True)
cfa=dict(fit=dict(chi2=float(st['chi2']),df=int(st['DoF']),cfi=float(st['CFI']),tli=float(st['TLI']),rmsea=float(st['RMSEA']),srmr=srmr(mod,d,E),n=int(len(d))))
load=ins[(ins['op']=='~')&(ins['rval'].isin(names))]
cfa['load']=[[r['lval'],r['rval'],float(r['Est. Std'])] for _,r in load.iterrows()]
cfa['ave']={};cfa['cr']={}
for g in names:
    l=np.array([x[2] for x in cfa['load'] if x[1]==g]);cfa['ave'][g]=float((l**2).mean());cfa['cr'][g]=float(l.sum()**2/(l.sum()**2+(1-l**2).sum()))
cv=ins[(ins['op']=='~~')&(ins['lval'].isin(names))&(ins['rval'].isin(names))&(ins['lval']!=ins['rval'])]
cfa['fcorr']=[[r['lval'],r['rval'],float(r['Est. Std'])] for _,r in cv.iterrows()]
m1=fit('G =~ '+' + '.join(E),d);s1=calc_stats(m1).T['Value']   # one-factor comparison model
cfa['one']=dict(chi2=float(s1['chi2']),df=int(s1['DoF']),cfi=float(s1['CFI']),tli=float(s1['TLI']),rmsea=float(s1['RMSEA']),srmr=srmr(m1,d,E))
out['CFA']=cfa
# ---- SEM: latents = SEM_GROUPS, structural paths = SEM_PATHS
sub=SEM_GROUPS;obs=sorted({a for a,b in SEM_PATHS if a not in GROUPS}|{b for a,b in SEM_PATHS if b not in GROUPS})
items=[e for g in sub for e in GROUPS[g]]
dd=df[items+obs].dropna().copy()
for o in obs: dd[o]=dd[o].astype(float)
tos={}
for a,b in SEM_PATHS: tos.setdefault(b,[]).append(a)
desc=spec(sub)+'\n'+'\n'.join(f"{b} ~ "+' + '.join(a) for b,a in tos.items())
ms=fit(desc,dd);ss=calc_stats(ms).T['Value'];si=ms.inspect(std_est=True)
paths=si[(si['op']=='~')&(si['lval'].isin(sub))&(si['rval'].isin(sub+obs))]
sem=dict(desc=desc,fit=dict(chi2=float(ss['chi2']),df=int(ss['DoF']),cfi=float(ss['CFI']),tli=float(ss['TLI']),rmsea=float(ss['RMSEA']),n=int(len(dd))),
 paths=[[r['rval'],r['lval'],float(r['Est. Std']),(None if str(r['p-value'])=='-' else float(r['p-value']))] for _,r in paths.iterrows()])
b={(p[0],p[1]):p[2] for p in sem['paths']}
# indirect effects: every chain a -> m -> c in SEM_PATHS (labelled draw/imm for the page = first / second chain)
chains=[(a,m,c) for a,m in SEM_PATHS for m2,c in SEM_PATHS if m==m2 and m in GROUPS and (a,m) in b and (m,c) in b]
sem['chains']=[list(c) for c in chains]
ind=[b[(a,m)]*b[(m,c)] for a,m,c in chains]
sem['ind_draw']=ind[0] if len(ind)>0 else 0.0;sem['ind_imm']=ind[1] if len(ind)>1 else 0.0
rng=np.random.default_rng(1);bs=[[] for _ in chains]
for k in range(SEM_BOOT):
    s=dd.iloc[rng.integers(0,len(dd),len(dd))]
    try:
        mm=Model(desc);mm.fit(s);ii=mm.inspect(std_est=True);pp=ii[(ii['op']=='~')&(ii['lval'].isin(sub))]
        g=lambda r,l:float(pp[(pp['rval']==r)&(pp['lval']==l)]['Est. Std'].iloc[0])
        v=[g(a,m)*g(m,c) for a,m,c in chains]
        for q,x in enumerate(v): bs[q].append(x)
    except Exception: pass
ci=lambda x:[float(np.percentile(x,2.5)),float(np.percentile(x,97.5))] if x else [0.0,0.0]
sem['boot']=dict(n=len(bs[0]) if bs else 0,draw=ci(bs[0] if bs else []),imm=ci(bs[1] if len(bs)>1 else []))
out['SEM']=sem
json.dump(out,open('out/part3.json','w'))
print('CFA',{k:round(v,3) for k,v in cfa['fit'].items()},'| SEM',{k:round(v,3) for k,v in sem['fit'].items()})
