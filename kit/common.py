"""Shared loader. Every script does `from common import *`."""
import json,os,warnings,numpy as np,pandas as pd
warnings.filterwarnings('ignore')
from config import *
os.makedirs(OUT,exist_ok=True)
def load():
    if DATA.lower().endswith('.sav'):
        import pyreadstat; d,_=pyreadstat.read_sav(DATA)
    else: d=pd.read_csv(DATA)
    for g,its in GROUPS.items(): d[g]=d[its].mean(axis=1)
    d['Appeal']=d[APPEAL].mean(axis=1)
    return d
df=load()
E=EXH
GRP={'Appeal':APPEAL,**GROUPS}
Ys=['Appeal']+TASTES+EXH+[TIME]
LBL=LABELS
