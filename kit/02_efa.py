"""STEP 2. EFA (10): PCA + Varimax on the 17 items, 5 components, matched to the five groups."""
from common import *
from scipy import stats
from factor_analyzer.factor_analyzer import calculate_kmo,calculate_bartlett_sphericity
out={}
X=df[E].dropna().values; n=len(X)
Rm=np.corrcoef(X,rowvar=False)
ev,evec=np.linalg.eigh(Rm);o=np.argsort(ev)[::-1];ev=ev[o];evec=evec[:,o]
kmo_i,kmo=calculate_kmo(df[E].dropna());chi,pb=calculate_bartlett_sphericity(df[E].dropna())
k=5;L=evec[:,:k]*np.sqrt(ev[:k])
def varimax(L,it=500,tol=1e-8):
  p,k=L.shape;Rr=np.eye(k);d=0
  for _ in range(it):
    Lr=L@Rr;u,s,vt=np.linalg.svd(L.T@(Lr**3-Lr@np.diag((Lr**2).sum(0))/p));Rr=u@vt;dn=s.sum()
    if dn<d*(1+tol):break
    d=dn
  return L@Rr
Lv=varimax(L)
# flip signs so major loadings positive; sort comps by naming
names=list(GRP.keys())[1:]
comp_of={}
assign={}
for j in range(k):
  if Lv[:,j].sum()<0:Lv[:,j]*=-1
for gi,g in enumerate(names):
  best=max(range(k),key=lambda j:np.mean([abs(Lv[E.index(e),j]) for e in GRP[g]]));assign[g]=best

order=[assign[g] for g in names];Lv=Lv[:,order]
expl=(Lv**2).sum(0)/len(E)*100
out['EFA']=dict(ev=[float(x) for x in ev],kmo=float(kmo),bart=float(chi),bartp=float(pb),bartdf=int(len(E)*(len(E)-1)/2),names=names,L=[[float(x) for x in r] for r in Lv],expl=[float(x) for x in expl],cum=float(expl.sum()),n=int(n),items=E)
# check each item's primary comp = our group
bad=[]
for gi,g in enumerate(names):
  for e in GRP[g]:
    if np.argmax(np.abs(Lv[E.index(e)]))!=gi:bad.append((e,g))
json.dump(out,open('out/part2.json','w'))
