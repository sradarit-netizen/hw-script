"""STEP 2. EFA (10), the SPSS way: Principal Axis Factoring + Varimax with Kaiser normalization, 5 factors (eigenvalue > 1).
Same defaults as SPSS FACTOR: communalities start at the squared multiple correlations, stop when they change < .001 (max 25)."""
from common import *
from factor_analyzer.factor_analyzer import calculate_kmo,calculate_bartlett_sphericity
out={}
X=df[E].dropna().values;n=len(X);p=len(E)
R=np.corrcoef(X,rowvar=False)
ev=np.sort(np.linalg.eigvalsh(R))[::-1];k=int((ev>1).sum())
kmo_i,kmo=calculate_kmo(df[E].dropna());chi,pb=calculate_bartlett_sphericity(df[E].dropna())
def paf(R,k,eps=1e-3,mx=25):
    h=1-1/np.diag(np.linalg.inv(R))
    for it in range(1,mx+1):
        A=R.copy();np.fill_diagonal(A,h);w,v=np.linalg.eigh(A);o=np.argsort(w)[::-1][:k]
        L=v[:,o]*np.sqrt(w[o]);g=(L**2).sum(1)
        if np.abs(g-h).max()<eps: break
        h=g
    return L*np.where(L.sum(0)<0,-1,1),it
def varimax_kaiser(L):
    h=np.sqrt((L**2).sum(1));A=L/h[:,None];Q=np.eye(L.shape[1]);s0=0
    for _ in range(5000):
        B=A@Q;u,s,vt=np.linalg.svd(A.T@(B**3-B*(B**2).sum(0)/len(L)));Q=u@vt
        if s.sum()<s0*(1+1e-13): break
        s0=s.sum()
    B=A@Q*h[:,None];return B*np.where(B.sum(0)<0,-1,1)
U,it=paf(R,k);V=varimax_kaiser(U)
rank=np.argsort(-(V**2).sum(0))                       # SPSS prints rotated factors from largest to smallest
names=list(GRP.keys())[1:]
best={g:max(range(k),key=lambda j:np.mean([abs(V[E.index(e),j]) for e in GRP[g]])) for g in names}
order=[best[g] for g in names];assert len(set(order))==k,'two groups landed on one factor'
Lv=V[:,order];fno=[int(list(rank).index(j))+1 for j in order];expl=(Lv**2).sum(0)/p*100
out['EFA']=dict(method='Principal Axis Factoring',ev=ev.tolist(),kmo=float(kmo),bart=float(chi),bartp=float(pb),bartdf=int(p*(p-1)/2),names=names,
 L=Lv.tolist(),U=U.tolist(),iters=it,fno=fno,expl=expl.tolist(),cum=float(ev[:k].sum()/p*100),cumx=float(expl.sum()),n=int(n),items=E)
bad=[(e,g) for gi,g in enumerate(names) for e in GRP[g] if np.argmax(np.abs(Lv[E.index(e)]))!=gi]
print('PAF iterations',it,'| items outside their group:',bad or 'none')
json.dump(out,open('out/part2.json','w'))
