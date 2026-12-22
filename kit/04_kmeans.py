"""STEP 4. K-means (13) + ANOVA by cluster. Final-project run 'C' = the two groups in config.KMEANS_VARS (z-scored), k = 2,3,4.
Runs 'A' (all 5 groups, z-scores) and 'B' (all 5, centred on own mean) are extra exploration shown on the comprehensive page."""
from common import *
from sklearn.metrics import silhouette_score
from scipy import stats
from statsmodels.stats.multicomp import pairwise_tukeyhsd
# ---- SPSS QUICK CLUSTER: SPSS's own choice of starting cases, means updated after each full pass, max 10 iterations
def init(X,k):
    M=X[:k].copy()
    for x in X[k:]:
        D=np.sqrt(((M[:,None]-M[None])**2).sum(2));D[np.diag_indices(k)]=np.inf;m,n=np.unravel_index(D.argmin(),D.shape)
        dx=np.sqrt(((M-x)**2).sum(1))
        if dx.min()>D[m,n]: M[n if dx[m]>dx[n] else m]=x
        else:
            p,q=np.argsort(dx,kind='stable')[:2]
            if dx[q]>D[p].min(): M[p]=x
    return M
def quick(X,k,mx=10):
    M=init(X,k)
    for it in range(1,mx+1):
        l=((X[:,None]-M[None])**2).sum(2).argmin(1);N=np.array([X[l==c].mean(0) for c in range(k)]);ch=np.sqrt(((N-M)**2).sum(1)).max();M=N
        if ch<1e-12:break
    l=((X[:,None]-M[None])**2).sum(2).argmin(1);return l,M,it,ch
T=df[TASTES].copy();Z=(T-T.mean())/T.std(ddof=1);cent=T.sub(T.mean(axis=1),axis=0)
PAIR=list(KMEANS_VARS);Y6=['Appeal']+TASTES;vis=df['Q1_Visited'].values
KM={}
def chi_ps(lab):
    ps={}
    for x in XA:
        t=pd.crosstab(lab,df[x].values);chi,p,dof,exp=stats.chi2_contingency(t.values,correction=False)
        ps[x]=dict(p=float(p),V=float(np.sqrt(chi/(len(df)*(min(t.shape)-1)))),low=float((exp<5).mean()*100))
    return ps
def anova(lab,used):
    lab=np.asarray(lab);ks=sorted(set(lab));res=[]
    for y in Y6:
        g=[df[y].values[lab==c] for c in ks];F,p=stats.f_oneway(*g);gm=df[y].mean()
        ssb=sum(len(x)*(x.mean()-gm)**2 for x in g);sst=((df[y]-gm)**2).sum()
        tk=pairwise_tukeyhsd(df[y].values,lab);pairs=[[int(r[0])+1,int(r[1])+1,float(round(float(r[3]),4))] for r in tk._results_table.data[1:]]
        res.append(dict(y=y,F=float(F),p=float(p),df1=len(ks)-1,df2=int(len(lab)-len(ks)),eta=float(ssb/sst),m=[float(x.mean()) for x in g],sd=[float(x.std(ddof=1)) for x in g],used=y in used,tk=pairs))
    return res
for run,M in [('A',Z),('B',cent)]:
    for k in (2,3,4):
        lb,ctr,_i,_c=quick(M.values,k)
        lab0=lb.copy();order=np.argsort([T[lb==c].mean().mean() for c in range(k)]) if run=='A' else np.argsort([-(lb==c).sum() for c in range(k)])
        mp={int(o):n for n,o in enumerate(order)};lb=np.array([mp[x] for x in lb])
        cl=[dict(n=int((lb==c).sum()),mean=[float(T[lb==c][t].mean()) for t in TASTES],dev=[float(cent[lb==c][t].mean()) for t in TASTES],vis=float(vis[lb==c].mean()*100)) for c in range(k)]
        KM[f'{run}{k}']=dict(cl=cl,ps=chi_ps(lb),sil=float(silhouette_score(M.values,lb)),lab=[int(x) for x in lb],inertia=float(((M.values-ctr[lab0])**2).sum()),an=anova(lb,TASTES if run=='A' else []))
KM['tastes']=TASTES;KM['sd']=[float(T[t].std(ddof=1)) for t in TASTES];KM['mu']=[float(T[t].mean()) for t in TASTES]
# final-project run
Zp=Z[PAIR];nm_generic=lambda z:' · '.join(f"{'high' if v>.35 else 'low' if v<-.35 else 'mid'} {n}" for n,v in zip(PAIR,z))
for k in (2,3,4):
    lab0,ctr,its,chg=quick(Zp.values,k);order=np.argsort(ctr.sum(1));mp={int(o):n for n,o in enumerate(order)};lb=np.array([mp[l] for l in lab0])
    cl=[];gen=[]
    for c in range(k):
        s=lb==c;mean=[float(T[s][t].mean()) for t in TASTES];z=[float(Zp[p][s].mean()) for p in PAIR]
        cl.append(dict(n=int(s.sum()),mean=mean,dev=[mean[j]-float(T[TASTES[j]].mean()) for j in range(5)],vis=float(vis[s].mean()*100),z=z));gen.append(nm_generic(z))
    # readable names, ordered low -> high on the summed centre
    names=gen
    if k==2: names=['Low on both','High on both']
    if k==4:   # middle two clusters are named after the variable they are higher on
        names=['Low on both']+[(PAIR[int(np.argmax([cl[c]['z'][0]-cl[c]['z'][1],cl[c]['z'][1]-cl[c]['z'][0]]))]+' fans') for c in (1,2)]+['Fans of both']
    KM[f'C{k}']=dict(spssno=[int(o)+1 for o in order],iters=its,cl=cl,ps=chi_ps(lb),sil=float(silhouette_score(Zp.values,lb)),lab=[int(x) for x in lb],nm=gen,names=names,an=anova(lb,PAIR))
    print('C',k,[c['n'] for c in cl],round(KM[f'C{k}']['sil'],3),names)
KM['pair']=PAIR
# silhouette of every pair x k (helps choose the pair)
sil=[]
import itertools
for a,b_ in itertools.combinations(TASTES,2):
    for k in (2,3,4):
        X=Z[[a,b_]].values;sil.append([a,b_,k,round(float(silhouette_score(X,quick(X,k)[0])),3)])
KM['pairsil']=sorted(sil,key=lambda r:-r[3])
json.dump({'KM':KM},open('out/part4.json','w'))
