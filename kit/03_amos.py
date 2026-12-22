"""STEP 3. CFA (11, all five groups) + SEM (12, path model), the Amos way: maximum likelihood, chi-square = (N-1)F,
first item of each group fixed to 1, C.R. from expected information, bias-corrected bootstrap. EDIT the model in config.py."""
from common import *
from scipy import stats
from scipy.optimize import minimize
names=list(GROUPS)
class ML:
    """RAM model. groups: latent->items, paths: (from,to), free covariances between latents that nothing points at."""
    def __init__(s,groups,paths=(),obs=()):
        s.lat=list(groups);s.items=[e for g in groups for e in groups[g]];s.ov=s.items+list(obs);s.all=s.ov+s.lat;ix={v:i for i,v in enumerate(s.all)};s.ix=ix
        m=len(s.all);s.A0=np.zeros((m,m));s.a=[];s.s=[];
        for g in groups:
            for q,e in enumerate(groups[g]):
                if q==0: s.A0[ix[e],ix[g]]=1
                else: s.a.append((ix[e],ix[g]))
        s.a+=[(ix[b],ix[a]) for a,b in paths]
        s.s=[(i,i) for i in range(m)];endo={b for a,b in paths};ex=[v for v in list(obs)+s.lat if v not in endo] 
        s.s+=[(ix[a],ix[b]) for i,a in enumerate(ex) for b in ex[i+1:]];s.p=len(s.ov);s.q=len(s.a)+len(s.s);s.df=s.p*(s.p+1)//2-s.q
    def mats(s,t):
        A=s.A0.copy();P=np.zeros_like(A);na=len(s.a)
        for x,(i,j) in zip(t[:na],s.a): A[i,j]=x
        for x,(i,j) in zip(t[na:],s.s): P[i,j]=P[j,i]=x
        B=np.linalg.inv(np.eye(len(A))-A);C=B@P@B.T;return A,P,B,C
    def dSig(s,t):
        A,P,B,C=s.mats(t);p=s.p;D=[]
        for i,j in s.a: M=np.outer(B[:p,i],C[j,:p]);D.append(M+M.T)
        for i,j in s.s: M=np.outer(B[:p,i],B[:p,j]);D.append(M if i==j else M+M.T)
        return D
    def f(s,t,S):
        try: A,P,B,C=s.mats(t)
        except np.linalg.LinAlgError: return 1e6,np.zeros_like(t)
        G=C[:s.p,:s.p];sg,ld=np.linalg.slogdet(G)
        if sg<=0 or np.linalg.eigvalsh(G)[0]<=0: return 1e6,np.zeros_like(t)
        Gi=np.linalg.inv(G);W=Gi@(G-S)@Gi;return ld+np.trace(S@Gi)-np.linalg.slogdet(S)[1]-s.p,np.array([(W*d).sum() for d in s.dSig(t)])
    def start(s,S):
        v=np.diag(S);t=[.8]*len(s.a);n=len(s.ov)
        for i,j in s.s: t.append((v[i]*(.5 if i<len(s.items) else 1) if i<n else .5) if i==j else .1)
        return np.array(t)
    def fit(s,S,N,t0=None):
        r=minimize(s.f,s.start(S) if t0 is None else t0,args=(S,),jac=True,method='BFGS',options=dict(gtol=1e-6,maxiter=2000));s.t=r.x;s.F=r.fun;s.N=N;s.gmax=float(np.abs(r.jac).max());return s
    def std(s):
        A,P,B,C=s.mats(s.t);sd=np.sqrt(np.diag(C));return A*sd[None,:]/sd[:,None],C/np.outer(sd,sd)
    def pval(s):
        Gi=np.linalg.inv(s.mats(s.t)[3][:s.p,:s.p]);D=[Gi@d for d in s.dSig(s.t)];I=np.array([[(a*b.T).sum() for b in D] for a in D])*(s.N-1)/2
        z=s.t/np.sqrt(np.diag(np.linalg.inv(I)));return 2*stats.norm.sf(np.abs(z))
def cov(d): return np.cov(d,rowvar=False,bias=True)
def indices(m,S):
    n=m.N-1;c=n*m.F;d=m.df;R=S/np.sqrt(np.outer(np.diag(S),np.diag(S)));cb=-n*np.linalg.slogdet(R)[1];db=m.p*(m.p-1)//2
    G=m.mats(m.t)[3][:m.p,:m.p];E_=(S-G)/np.sqrt(np.outer(np.diag(S),np.diag(S)))
    return dict(chi2=float(c),df=d,cfi=float(1-max(c-d,0)/max(cb-db,c-d,0)),tli=float((cb/db-c/d)/(cb/db-1)),rmsea=float(np.sqrt(max(c-d,0)/(d*n))),srmr=float(np.sqrt((E_[np.tril_indices(m.p)]**2).mean())),p=float(stats.chi2.sf(c,d)),n=m.N)
d=df[E].dropna();out={}
# ---- CFA: every group is a latent factor, all factors correlate
m=ML(GROUPS);S=cov(d[m.ov].values.astype(float));m.fit(S,len(d));A,C=m.std();ix=m.ix;assert m.gmax<1e-3
cfa=dict(fit=indices(m,S),load=[[e,g,float(A[ix[e],ix[g]])] for g in names for e in GROUPS[g]],ave={},cr={})
for g in names:
    l=np.array([x[2] for x in cfa['load'] if x[1]==g]);cfa['ave'][g]=float((l**2).mean());cfa['cr'][g]=float(l.sum()**2/(l.sum()**2+(1-l**2).sum()))
cfa['fcorr']=[[a,b,float(C[ix[a],ix[b]])] for i,a in enumerate(names) for b in names[i+1:]]
m1=ML({'G':E});S1=cov(d[m1.ov].values.astype(float));m1.fit(S1,len(d));cfa['one']=indices(m1,S1)     # one-factor comparison model
out['CFA']=cfa
# ---- SEM: latents = SEM_GROUPS, structural paths = SEM_PATHS (no covariance between the disturbances, as drawn)
sub={g:GROUPS[g] for g in SEM_GROUPS};obs=sorted({v for q in SEM_PATHS for v in q if v not in GROUPS})
s=ML(sub,SEM_PATHS,obs);dd=df[s.ov].dropna().astype(float).values;SS=cov(dd);s.fit(SS,len(dd));assert s.gmax<1e-3
A,C=s.std();pv=dict(zip(s.a,s.pval()));ix=s.ix;b={(a,c):float(A[ix[c],ix[a]]) for a,c in SEM_PATHS}
sem=dict(desc=' ; '.join(f'{a} -> {c}' for a,c in SEM_PATHS),fit=indices(s,SS),paths=[[a,c,b[(a,c)],float(pv[(ix[c],ix[a])])] for a,c in SEM_PATHS])
chains=[(a,q,c) for a,q in SEM_PATHS for q2,c in SEM_PATHS if q==q2 and q in GROUPS]
sem['chains']=[list(c) for c in chains];ind=[b[(a,q)]*b[(q,c)] for a,q,c in chains]
sem['ind_draw']=ind[0] if ind else 0.0;sem['ind_imm']=ind[1] if len(ind)>1 else 0.0
rng=np.random.default_rng(1);bs=[];t0=s.t.copy();bm=ML(sub,SEM_PATHS,obs)
for _ in range(SEM_BOOT):
    z=dd[rng.integers(0,len(dd),len(dd))];bm.fit(cov(z),len(dd),t0)
    if bm.gmax<1e-2 and bm.F<1e5: a_,_c=bm.std();bs.append([a_[ix[q],ix[a]]*a_[ix[c],ix[q]] for a,q,c in chains])
bs=np.array(bs)
def bc(x,e):
    z0=stats.norm.ppf((x<e).mean());return [float(np.percentile(x,100*stats.norm.cdf(2*z0+z))) for z in (-1.959964,1.959964)]
ci=[bc(bs[:,q],ind[q]) for q in range(len(chains))] if len(bs) else []
sem['boot']=dict(n=len(bs),draw=ci[0] if ci else [0,0],imm=ci[1] if len(ci)>1 else [0,0])
out['SEM']=sem;json.dump(out,open('out/part3.json','w'))
print('CFA',{k:round(v,3) for k,v in cfa['fit'].items()},'\nSEM',{k:round(v,3) for k,v in sem['fit'].items()},'\n',[(a,c,round(x,3),round(y,4)) for a,c,x,y in sem['paths']],'indirect',np.round(ind,3),sem['boot'])
