"""Read the .sav and build base.json: descriptives, t-test, one-way, two-way, crosstab inputs, per-person rows.
Per-person rows hold ANSWERS ONLY. ID, Timestamp and Email are never read into the json."""
"""STEP 0. base.json: descriptives, t-test (03), one-way ANOVA (04), two-way ANOVA (05), exhibit stats, per-person ANSWERS (no ID/email)."""
import itertools
from common import *
from scipy import stats
import statsmodels.api as sm,statsmodels.formula.api as smf
from statsmodels.stats.multicomp import pairwise_tukeyhsd
YS=Ys
COLS=XA+YS
r2=lambda x:round(float(x),6)   # keep precision; the pages round when they display
def tt(x,y):
    s=df[[x,y]].dropna();lv=sorted(s[x].unique());a=s[s[x]==lv[0]][y];b=s[s[x]==lv[1]][y]
    lev=stats.levene(a,b,center='mean');t,p=stats.ttest_ind(a,b);tw,pw=stats.ttest_ind(a,b,equal_var=False)
    va,vb=a.var(ddof=1)/len(a),b.var(ddof=1)/len(b);dfw=(va+vb)**2/(va**2/(len(a)-1)+vb**2/(len(b)-1))
    sp=np.sqrt(((len(a)-1)*a.var(ddof=1)+(len(b)-1)*b.var(ddof=1))/(len(a)+len(b)-2))
    return dict(lv=[int(v) for v in lv],m=[r2(a.mean()),r2(b.mean())],sd=[r2(a.std(ddof=1)),r2(b.std(ddof=1))],n=[len(a),len(b)],levF=r2(lev.statistic),levp=float(lev.pvalue),t=r2(t),df=len(a)+len(b)-2,p=float(p),tw=r2(tw),dfw=round(float(dfw),3),pw=float(pw),d=r2((b.mean()-a.mean())/sp))
T={f'{x}|{y}':tt(x,y) for x in X2 for y in YS}
def aov(x,y):
    s=df[[x,y]].dropna();lv=sorted(s[x].unique());g=[s[s[x]==l][y] for l in lv]
    F,p=stats.f_oneway(*g);gm=s[y].mean();ssb=sum(len(v)*(v.mean()-gm)**2 for v in g);sst=((s[y]-gm)**2).sum()
    lev=stats.levene(*g,center='mean');tk=pairwise_tukeyhsd(s[y].values,s[x].values)
    pairs=[]
    for i,j in itertools.combinations(range(len(lv)),2):
        diff=g[j].mean()-g[i].mean();raw=stats.ttest_ind(g[i],g[j]).pvalue
        pt=float([r[3] for r in tk._results_table.data[1:] if float(r[0])==lv[i] and float(r[1])==lv[j]][0])
        mse=sum(((v-v.mean())**2).sum() for v in g)/(len(s)-len(lv));tt_=diff/np.sqrt(mse*(1/len(g[i])+1/len(g[j])))
        sch=float(stats.f.sf(tt_*tt_/(len(lv)-1),len(lv)-1,len(s)-len(lv)))   # Scheffe
        pairs.append([int(lv[i]),int(lv[j]),r2(diff),pt,sch])
    return dict(g=[[int(l),r2(v.mean()),r2(v.std(ddof=1)),len(v)] for l,v in zip(lv,g)],F=r2(F),df1=len(lv)-1,df2=len(s)-len(lv),p=float(p),eta=round(float(ssb/sst),3),levp=float(lev.pvalue),pairs=pairs)
A={f'{x}|{y}':aov(x,y) for x in X3 for y in YS}
def tw(x1,x2,y):
    s=df[[x1,x2,y]].dropna().copy();s.columns=['a','b','y']
    m=smf.ols('y ~ C(a, Sum)*C(b, Sum)',s).fit();an=sm.stats.anova_lm(m,typ=3)
    rows=[]
    for k in ['C(a, Sum)','C(b, Sum)','C(a, Sum):C(b, Sum)']:
        r=an.loc[k];rows.append([r2(r['F']),int(r['df']),float(r['PR(>F)']),round(float(r['sum_sq']/(r['sum_sq']+an.loc['Residual','sum_sq'])),3)])
    cells=[];la=sorted(s.a.unique());lb=sorted(s.b.unique());small=0;full=True
    for i,a in enumerate(la):
        for j,b in enumerate(lb):
            c=s[(s.a==a)&(s.b==b)].y
            if len(c)==0:full=False;continue
            if len(c)<5:small+=1
            cells.append([int(a),int(b),r2(c.mean()),len(c)])
    return dict(rows=rows,dfr=int(an.loc['Residual','df']),F=r2(m.fvalue),dfm=int(m.df_model),p=float(m.f_pvalue),r2=round(float(m.rsquared),3),full=full,small=small,cells=cells)
TW={}
for x1,x2 in itertools.combinations(XA,2):
    for y in YS:
        if not (df[[x1,x2]].dropna().groupby([x1,x2]).size().shape[0]==df[x1].nunique()*df[x2].nunique()): continue   # skip pairs with empty cells
        try: TW[f'{x1}|{x2}|{y}']=tw(x1,x2,y)
        except Exception as e: pass
EX={}
for e in EXH:
    v=df[e].dropna();t3,p3=stats.ttest_1samp(v,3);EX[e]=dict(m=round(float(v.mean()),3),sd=round(float(v.std(ddof=1)),3),n=len(v),dist=[int((v==k).sum()) for k in range(1,6)],p3=float(p3),t3=r2(t3))
CORR=[[round(float(df[a].corr(df[b])),3) for b in EXH] for a in EXH]
ap=df['Appeal'];q=df[TIME].dropna()
t1,p1=stats.ttest_1samp(ap,3);tp,pp=stats.ttest_rel(df['E09'],df['E12'])
base=dict(X2=X2,X3=X3,XA=XA,Ys=YS,LB=LABELS,cols=COLS,P=[[float(v) if pd.notna(v) else None for v in r] for r in df[COLS].values.tolist()],T=T,A=A,TW=TW,
 appeal=dict(m=r2(ap.mean()),sd=r2(ap.std(ddof=1)),med=r2(ap.median()),skew=r2(stats.skew(ap,bias=False)),min=r2(ap.min()),max=r2(ap.max())),
 q18=dict(m=round(float(q.mean()),3),sd=round(float(q.std(ddof=1)),3),med=float(q.median()),skew=r2(stats.skew(q,bias=False)),n=len(q),max=float(q.max())),
 paired=dict(m1=r2(df['E09'].mean()),m2=r2(df['E12'].mean()),t=r2(tp),df=len(df)-1,p=float(pp)),onesample=dict(m=r2(ap.mean()),t=r2(t1),df=len(df)-1,p=float(p1)),
 EX=EX,CORR=CORR,CNT={x:{str(int(k)):int(v) for k,v in df[x].value_counts().sort_index().items()} for x in XA},GRP={'Appeal':APPEAL,**GROUPS})
json.dump(base,open(f'{OUT}/base.json','w'),separators=(',',':'),allow_nan=False)
print('base.json written:',len(T),'t-tests,',len(A),'one-way,',len(TW),'two-way')
