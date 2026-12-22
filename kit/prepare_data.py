"""STEP 0. Turn the questionnaire file you uploaded into data/teamlab_answers.csv. No password needed.
Usage: python3 prepare_data.py path/to/TeamLab_Questionnaire_clean.sav     (a .csv with the same column names works too)
       python3 prepare_data.py                                              (looks for one .sav / .csv inside data/)
Keeps the 29 answer columns only. Names, emails, IDs and timestamps are never copied. Row order is kept (K-means depends on it)."""
import sys,os,glob,hashlib
import pandas as pd
from config import XA,EXH,TIME
OUT_='data/teamlab_answers.csv';COLS=XA+EXH+[TIME]
SAME='3f0cbffb264ba8a4';ROWS='a91577dfd92ba06f'      # fingerprints of the class file (n = 205)
if len(sys.argv)>1: src=sys.argv[1]
else:
    c=[f for f in glob.glob('data/*') if f.lower().endswith(('.sav','.csv')) and os.path.abspath(f)!=os.path.abspath(OUT_)]
    if len(c)>1: sys.exit('More than one data file in kit/data/: '+', '.join(c)+'. Run: python3 prepare_data.py <the one to use>')
    if not c and os.path.exists(OUT_): c=[OUT_]
    if not c: sys.exit('No data yet. Upload TeamLab_Questionnaire_clean.sav, then: python3 prepare_data.py path/to/it.sav')
    src=c[0]
if not os.path.exists(src): sys.exit(f'File not found: {src}')
if src.lower().endswith('.sav'):
    import pyreadstat; d,_=pyreadstat.read_sav(src)
else: d=pd.read_csv(src,encoding='utf-8-sig')
low={str(c).strip().lower():c for c in d.columns}
miss=[c for c in COLS if c.lower() not in low]
if miss: sys.exit(f'STOP: {len(miss)} columns are missing: {", ".join(miss)}\nThis looks like a raw or different export. Use the cleaned class file TeamLab_Questionnaire_clean.sav. Do not guess the missing columns.')
d=d[[low[c.lower()] for c in COLS]];d.columns=COLS
bad=[c for c in COLS if not pd.api.types.is_numeric_dtype(d[c])]
if bad: sys.exit(f'STOP: these columns hold text, not codes: {", ".join(bad)}. Use the .sav, not a CSV exported with labels.')
d=d.astype(float)
lines=[','.join('' if pd.isna(v) else f'{v:g}' for v in r) for r in d.values.tolist()]
h=lambda x:hashlib.sha256('\n'.join(x).encode()).hexdigest()[:16]
if '--fingerprint' in sys.argv: print(h(lines),h(sorted(lines)));sys.exit()
d.to_csv(OUT_,index=False)
print(f'Data ready: {len(d)} people, {len(COLS)} columns, from {os.path.basename(src)}')
if h(lines)==SAME: print('CHECK: identical to the class file. Numbers will match the pages on GitHub.')
elif h(sorted(lines))==ROWS: print('CHECK: same answers but in a DIFFERENT ROW ORDER. K-means will change. Use the original row order.')
else: print('CHECK: NOT the same data as the pages on GitHub (different version or cleaning). Every number can change. Tell the user before going on.')
