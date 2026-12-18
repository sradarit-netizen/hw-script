"""Open both built pages in headless Chromium and report JS errors. Usage: python3 check.py [out]   (needs: pip install playwright; playwright install chromium)"""
import sys
from playwright.sync_api import sync_playwright
o=sys.argv[1] if len(sys.argv)>1 else 'out'
import os
with sync_playwright() as p:
    b=p.chromium.launch();bad=0
    for f in ['teach.html','journey.html']:
        pg=b.new_page(viewport={'width':1320,'height':900});errs=[]
        pg.on('pageerror',lambda e:errs.append(str(e)))
        pg.on('console',lambda m:errs.append(m.text) if m.type=='error' and 'net::' not in m.text else None)
        pg.route('**/cdn.jsdelivr.net/**',lambda r:r.abort())
        pg.goto('file://'+os.path.abspath(f'{o}/{f}'));pg.wait_for_timeout(500)
        if f=='teach.html':
            for n in [f'{i:02d}' for i in range(1,14)]:
                pg.click(f'nav div:has(span.n:text-is("{n}"))');pg.wait_for_timeout(80)
        else:
            for n in range(1,14): pg.goto('file://'+os.path.abspath(f'{o}/{f}')+f'#m{n:02d}');pg.reload();pg.wait_for_timeout(80)
        print(f,'errors:',errs or 'none');bad+=len(errs)
    b.close();sys.exit(1 if bad else 0)
