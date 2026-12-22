# kit/: rebuild the TeamLab pages

```
pip install -r requirements.txt
bash run_all.sh path/to/TeamLab_Questionnaire_clean.sav   # no password needed; ~3 min  ->  out/teach.html and out/journey.html
python3 check.py       # opens both headless, expect "errors: none" twice  (playwright install chromium, once)
bash encrypt.sh "<password>"   # Soraya only, before publishing -> out/locked/  (needs Node)
```

Open `out/teach.html` or `out/journey.html` directly in a browser to preview (they work offline except for the web fonts).

| File | Job |
|---|---|
| `config.py` | **The only file most edits need.** Variables, five groups, AMOS model, K-means pair and k, highlighted results, labels. |
| `prepare_data.py` | Reads the uploaded .sav / .csv, keeps the 29 answer columns, checks it is the class file. |
| `common.py` | Loads the data and builds the Appeal and taste scores. |
| `00_base.py` ... `04_kmeans.py` | The statistics, one step per group of chapters (see `docs/STAT_MAP.md`). Each writes a json into `out/`. |
| `05_build.py` + `journey_data.py` | Merge the json, fill the page templates, write the two pages. |
| `templates/teach_template.html` | Comprehensive page (`__DATA__` is replaced by the data). |
| `templates/journey_template.html` | Present page (`__J__` = slide sentences, `__M__` = chart data). |
| `check.py` | Headless open of both pages, reports JS errors. |
| `encrypt.sh` | staticrypt lock before pushing. |
| `docs/` | Data dictionary, chapter map, TA requirements, recipes for common changes. |

Python 3.13 was used. Results from the scripts follow SPSS defaults. The unrotated Factor Matrix was checked against our real SPSS output and matches. CFA/SEM use the AMOS formulas (ML, chi-square = (N-1)F), and K-means uses SPSS's own way of picking starting cases; check both once against your own AMOS / SPSS run.
