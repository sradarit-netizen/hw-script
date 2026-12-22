"""STEP 5. Merge everything and fill the two page templates -> teach.html (comprehensive) and journey.html (present)."""
import json,glob,re
from config import OUT
d=json.load(open(f'{OUT}/base.json'))
for i in (1,2,3,4): d.update(json.load(open(f'{OUT}/part{i}.json')))
json.dump(d,open(f'{OUT}/data.json','w'),separators=(',',':'),allow_nan=False)
t=open('templates/teach_template.html').read().replace('__DATA__',json.dumps(d,separators=(',',':'),allow_nan=False))
open(f'{OUT}/teach.html','w').write(t)
_teach=t
from config import *
exec(open('journey_data.py').read())          # builds J (sentences) and M (chart data) from d
html=open('templates/journey_template.html').read().replace('__J__',json.dumps(J)).replace('__M__',json.dumps(M,default=float,separators=(',',':')))
open(f'{OUT}/journey.html','w').write(html)
# speaker notes on the comprehensive page too (same text as the present page)
open(f'{OUT}/teach.html','w').write(_teach.replace('__SPN__',json.dumps(dict(notes=J['notes'],who=J['who']))))
print('wrote',f'{OUT}/teach.html',f'{OUT}/journey.html')
