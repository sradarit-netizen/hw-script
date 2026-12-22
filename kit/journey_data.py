"""Builds J (sentences on the slides) and M (chart data) for journey.html. Which variables are highlighted comes from config.HIGHLIGHT."""
from scipy.stats import t as _t
H=HIGHLIGHT
EXNAME={'E01':'Crystal Universe','E02':'Flowers and People','E03':'Flutter of Butterflies','E04':'Ever Blossoming Life II','E05':'Cold Life','E06':'Black Waves','E07':'Nirvana','E08':'Light in Dark','E09':'Graffiti Nature','E10':'Sketch Aquarium','E11':'Sketch Town','E12':'Sketch Town Papercraft','E13':'Light Ball Orchestra','E14':'Hopscotch for Geniuses','E15':'Story of the Time…','E16':'A Table where Little People Live','E17':'Connecting! Block Town'}
LBd=d['LB']
f2=lambda x:f"{x:.2f}"
def f3(x): return ('<.001' if x<.001 else f"{x:.3f}".lstrip('0'))
def pp(x): return 'p '+('< .001' if x<.001 else '= '+f"{x:.3f}".lstrip('0'))
tx,ty=H['ttest'];ax,ay=H['anova'];wx1,wx2,wy=H['twoway']
t=d['T'][f'{tx}|{ty}']; a=d['A'][f'{ax}|{ay}']; w=d['TW'][f'{wx1}|{wx2}|{wy}']
cells={(c[0],c[1]):c[2] for c in w['cells']}
cx,cy=H['crosstab'];G=d['CT'][f'{cx}|{cy}'];rows=G['n'];cl=[sum(r[j] for r in rows) for j in range(len(rows[0]))]
rp=[[r[j]/sum(r) for j in range(len(r))] for r in rows]
j0=max(range(len(cl)),key=lambda j:abs(rp[0][j]-rp[1][j]));hi,lo=(0,1) if rp[0][j0]>rp[1][j0] else (1,0)
N=lambda v:NICE.get(v,v)
cp=[rows[1][j]/cl[j] for j in range(len(cl))];jlo=min(range(len(cl)),key=lambda j:cp[j]);jhi=max(range(len(cl)),key=lambda j:cp[j])
LV=lambda v,x:SHORT.get(v,{}).get(str(int(x)),LBd[v][str(int(x))])
T5=['Drawing','Exploratory','Abstract','Immersive','Biological']
best=max(((d['R'][f'{x}|{y}'][0],x,y) for i,x in enumerate(T5) for y in T5[i+1:]))
sx,sy=H['scatter']
mry=H['regress_y'];mr=d['MR'][mry];dx,dy,dref=H['dummy'];dl=H['dummy_level'];dm=d['DM'][f'{dx}|{dy}|{dref}']; gr=[r for r in dm['rows'] if r['l']==dl][0]
cvx,cvy=H['curve'];cv=d['CV'][f'{cvx}|{cvy}']; bestcv=max(v['r2'] for v in cv.values())
cf=d['CFA']['fit']; cfo=d['CFA']['one']; sm={(p[0],p[1]):p for p in d['SEM']['paths']}
from config import KMEANS_K,GROUPS as _G
km=d['KM'][f'C{KMEANS_K}']; sizes=[c['n'] for c in km['cl']]; vis=[round(c['vis']) for c in km['cl']]
oth=max([a for a in km['an'] if not a['used'] and a['y']!='Appeal'],key=lambda a:a['F'])
J=dict(
 n=205, visited=62,
 s01=f"{N(cy)} and {N(cx)} are {'linked' if G['p']<.05 else 'not clearly linked'} (V = {G['V']:.2f}, {pp(G['p'])}): {LV(cx,G['r'][1])} are {cp[jlo]*100:.0f}% of those who see {LV(cy,G['c'][jlo])} but {cp[jhi]*100:.0f}% of those who see {LV(cy,G['c'][jhi])}.",
 s02=f"The typical visitor rates the exhibits {f2(d['appeal']['m'])} out of 5 (SD {f2(d['appeal']['sd'])}); time spent is very skewed, median {d['q18']['med']:.0f} s.",
 s03=f"{N(ty)} is {'higher' if t['m'][1]>t['m'][0] else 'lower'} for {LV(tx,t['lv'][1])} than {LV(tx,t['lv'][0])}: {f2(t['m'][1])} vs {f2(t['m'][0])}, {pp(t['p'])}.",
 s04=f"{N(ay)} by {N(ax)}: "+', '.join(f"{LV(ax,g[0])} {f2(g[1])}" for g in a['g'])+f" ({pp(a['p'])}).",
 s05=f"{N(wy)} by {N(wx1)} and {N(wx2)}: "+'; '.join(f"{LV(wx2,g)} {f2(cells[(0,g)])} → {f2(cells[(1,g)])}" for g in (1,2))+f" (interaction {pp(w['rows'][2][2])}).",
 s06=f"{best[1]} and {best[2]} rise together (r = {best[0]:.2f}, {pp(d['R'][best[1]+'|'+best[2]][1])}): people who like one like the other.",
 s07=f"The other four tastes together explain {mr['r2']*100:.0f}% of {mry} (R² = {mr['r2']:.2f}).",
 s08=f"Compared with {LV(dx,dref)}, {LV(dx,dl)} score {gr['B']:+.2f} on {N(dy)} ({pp(gr['p'])}), other predictors held fixed.",
 s09=f"{N(cvx)} vs {N(cvy)}: R² = {cv['linear']['r2']:.2f} as a line, {bestcv:.2f} at best. The curve does not bend in a useful way.",
 s10=f"The 17 exhibit ratings fall into five taste groups; five eigenvalues above 1 carry {d['EFA']['cum']:.0f}% of the variance (KMO = {d['EFA']['kmo']:.2f}).",
 s11=f"The five-group model fits moderately (CFI = {cf['cfi']:.3f}, RMSEA = {cf['rmsea']:.3f}), far better than one general factor (CFI = {cfo['cfi']:.3f}).",
 s12=' and '.join(f"{N(p[0])} → {N(p[1])} (β = {p[2]:.2f}, {pp(p[3])})" for p in [q for q in d['SEM']['paths'] if q[0] not in _G][:2]),
 s13=f"Clustering on {' and '.join(d['KM']['pair'])} gives {len(sizes)} types ({' · '.join(map(str,sizes))} people). They also differ on {oth['y']}, which was not used to cluster: from {min(oth['m']):.2f} ({km['names'][oth['m'].index(min(oth['m']))]}) to {max(oth['m']):.2f} ({km['names'][oth['m'].index(max(oth['m']))]}), F({oth['df1']}, {oth['df2']}) = {oth['F']:.1f}, {pp(oth['p'])}.",
 cnt={k:d['CNT'][k] for k in ['Q1_Visited','Gender','Education','Field_group','GroupSize','ExhibitsYear','TimeAtExhibit']})
for k,v in J.items():
    if k.startswith('s'): print(k,v)

import numpy as np
cols=d['cols'];P=d['P'];ci={c:i for i,c in enumerate(cols)}
col=lambda n:[r[ci[n]] for r in P]
ap=col('Appeal');hist=[0]*9
for v in ap: hist[min(8,int((v-1)/.5))]+=1
dr=col(sx);ex=col(sy)
r=d['R'][f'{sx}|{sy}'];sr=d['SR'].get(f'{sx}|{sy}')
b1=np.polyfit(dr,ex,1)
c01=G;fl=d['LB'][cy]
from scipy.stats import chi2_contingency as _cc, chi2 as _c2
_lr,_lrp,_,_=_cc(np.array(rows),correction=False,lambda_='log-likelihood')
_x=np.array(col(cx),float);_y=np.array(col(cy),float);_r=np.corrcoef(_x,_y)[0,1];_lbl=(len(_x)-1)*_r*_r;_lblp=float(_c2.sf(_lbl,1))
_e=np.outer([sum(r) for r in rows],cl)/sum(cl)
M=dict(
 c01=dict(chi=c01['chi'],df=c01['df'],p=c01['p'],V=c01['V'],phi=float(np.sqrt(c01['chi']/sum(cl))),lr=float(_lr),lrp=float(_lrp),lbl=float(_lbl),lblp=_lblp,low=int((_e<5).sum()),cells=int(_e.size),minexp=float(_e.min()),rl=[d['LB'][cx][str(int(x))] for x in c01['r']],f=[dict(name=fl[str(j+1)],n=[c01['n'][0][j],c01['n'][1][j]]) for j in range(len(cl))]),
 ap=dict(m=d['appeal']['m'],sd=d['appeal']['sd'],med=d['appeal']['med'],min=d['appeal']['min'],max=d['appeal']['max'],skew=d['appeal']['skew']),hist=hist,
 t=dict(m=t['m'],sd=t['sd'],n=t['n'],t=t['t'],df=t['df'],p=t['p'],d=t['d'],levF=t['levF'],levp=t['levp'],tw=t['tw'],dfw=t['dfw'],pw=t['pw'],tc=float(_t.ppf(.975,t['df'])),tcw=float(_t.ppf(.975,t['dfw']))),
 a=dict(g=a['g'],F=a['F'],df1=a['df1'],df2=a['df2'],p=a['p'],eta=a['eta'],lb=[LBd[ax][str(int(g[0]))] for g in a['g']]),
 w=dict(rows=w['rows'],dfr=w['dfr'],Fm=w['F'],dfm=w['dfm'],pm=w['p'],r2=w['r2'],c={g:[cells[(0,g)],cells[(1,g)]] for g in (1,2)},F=w['rows'][2][0],df1=w['rows'][2][1],df2=w['dfr'],p=w['rows'][2][2]),
 r6=dict(r=r[0],p=r[1],a=float(b1[1]),b=float(b1[0])),pts6=[[x,y] for x,y in zip(dr,ex)],
 mr=dict(rows=mr['rows'],r2=mr['r2'],adj=mr['adj'],n=mr['n'],const=mr['const'],F=mr['F'],df1=mr['df1'],df2=mr['df2'],pF=mr['pF']),
 dm=dict(const=dm['const'],rows=dm['rows'],vis=dm['vis'],r2=dm['r2'],F=dm['F'],df1=dm['df1'],df2=dm['df2'],pF=dm['pF'],refn=dm['refn']),
 cv={k:dict(r2=v['r2'],co=v['co'],F=v['F'],p=v['p'],n=v['n']) for k,v in cv.items()},pts9=[[x,y] for x,y in zip(col('Q18_sec'),ap)],
 efa=dict(ev=d['EFA']['ev'],kmo=d['EFA']['kmo'],bart=d['EFA']['bart'],df=d['EFA']['bartdf'],bp=d['EFA']['bartp'],cum=d['EFA']['cum'],cumx=d['EFA']['cumx'],U=d['EFA']['U'],iters=d['EFA']['iters'],nm=[EXNAME[e] for e in d['EFA']['items']],items=d['EFA']['items']),
 cf=dict(tli=cf['tli'],chi=cf['chi2'],df=cf['df'],cfi=cf['cfi'],rmsea=cf['rmsea'],srmr=cf['srmr']),cf1=dict(chi=cfo['chi2'],df=cfo['df'],tli=cfo['tli'],cfi=cfo['cfi'],rmsea=cfo['rmsea'],srmr=cfo['srmr']),
 se=dict(cfi=d['SEM']['fit']['cfi'],rmsea=d['SEM']['fit']['rmsea'],p=[[p[2],p[3]] for p in d['SEM']['paths']]),
 knames=km['names'],km=[dict(n=c['n'],mean=c['mean'],vis=c['vis'],z=c['z']) for c in km['cl']],tastes=d['KM']['tastes'],km2=dict(p=km['ps']['Q1_Visited']['p']),kan=km['an'],kq=km['sq'],koth=oth,cload=d['CFA']['load'],amosimg='data:image/jpeg;base64,'+__import__('base64').b64encode(open('assets/amos_cfa_5groups.jpg','rb').read()).decode(),kpair=d['KM']['pair'])
M['PP']={c:[round(x,2) if isinstance(x,float) else x for x in col(c)] for c in cols};M['LB']=d['LB'];M['lab13']=d['KM']['A3']['lab']
import re
for k in list(J):
    if k.startswith('s') and isinstance(J[k],str):
        J[k]=re.sub(r'((?:r|R²|β|CFI|RMSEA|KMO|V) = )0\.',r'\1.',J[k])

import speaker_notes as _sn
J['notes']=_sn.notes(globals());J['who']=_sn.WHO
