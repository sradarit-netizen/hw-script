# CLAUDE.md: read this first

You are helping a teammate edit the **TeamLab final project** (NTUT *Research Method*, SPSS course). The project is a pair of black-and-white interactive pages built from one questionnaire (n = 205). Everything is rebuilt by scripts in `kit/`. Change the config or a script, rebuild, check, then lock the pages and push.

## What exists
| File | What it is |
|---|---|
| `teach.html` (root, locked) | **Comprehensive mode**: 13 chapters (01-13), one tab each, every valid variable pair pickable. For teaching teammates. |
| `journey.html` (root, locked) | **Present mode**: one-screen "universe" (black = data and variables, pink = tool, blue = what we found), then 13 SPSS-style method pages. For the talk. Pink tags open `#mNN`. |
| `index.html` (root) | Soraya's phone rehearsal page. **Never touch it.** |
| `kit/` | Everything needed to rebuild both pages. Start at `kit/README.md`. |

The two pages link to each other (View: Comprehensive | Present). They must stay in the same folder.

## The project in one paragraph
Visitors to a TeamLab exhibition rated 17 exhibits (E01-E17, 1-5). The 17 items form five taste groups (Drawing, Exploratory, Abstract, Immersive, Biological) plus an overall Appeal score. The category variables are Visited before, Gender, Education, Field, GroupSize, ExhibitsYear, TimeAtExhibit and four Rank variables. Chapters 01-13 are the SPSS weeks: crosstab, describe, t-test, one-way ANOVA, two-way ANOVA, correlation, multiple regression, dummy regression, curve estimation, EFA, CFA, SEM, K-means + ANOVA. Details: `kit/docs/STAT_MAP.md` and `kit/docs/DATA_DICTIONARY.md`.

## The TA's final requirements (`kit/docs/TA_REQUIREMENTS.md`)
1. AMOS analysis with all five groups, 2. K-means on two of the five groups, 3. ANOVA on the clusters, 4. interpret the real results. (5, slides + script, is replaced by these interactive pages.) Chapters 11 and 13 carry a star for this. Extra analyses on 1-3 are fine; the starred one is the one to highlight.

## How the build works
```
the questionnaire .sav the user uploaded (no password needed)
   -> prepare_data.py data/teamlab_answers.csv  (29 answer columns, checked against the class file)
   -> 00_base.py      base.json   (descriptives, t-test, one-way, two-way)
   -> 01_advanced.py  part1.json  (crosstab, correlation, regressions, curves)
   -> 02_efa.py       part2.json  (EFA)
   -> 03_amos.py      part3.json  (CFA + SEM)
   -> 04_kmeans.py    part4.json  (K-means + ANOVA by cluster)
   -> 05_build.py     out/teach.html + out/journey.html
        uses templates/*.html (the page code) and journey_data.py (slide sentences + chart data)
```
`bash kit/run_all.sh path/to/file.sav` runs all of it (about 3 min). Everything user-editable is in **`kit/config.py`**. Read it before anything else.

## Rules that must hold (do not break these)
**Privacy**
- Never put names, emails, IDs, timestamps or free text in a page or in git. Per-person rows hold answers only.
- The repo is public. The pages contain everyone's answers, so **lock them with `kit/encrypt.sh` before pushing**. Never commit the decrypted CSV, a `.sav`, or `out/*.html`. Never write the password in any file. Only Soraya locks and publishes.
- Never touch `index.html`.

**Style (B/W study print)**
- Black and white. Sharp corners, 2 px lines, dotted grid, no gradients or shadows, no colour emoji.
- Red `#FF2A1F` only for "the test says this is real" on the comprehensive page. The present page also uses blue `#1F3BFF` and pink `#FF2E93`, as designed.
- Fonts: Instrument Serif (headlines), Geist (body), Geist Mono (labels). Never substitute a font. If one cannot load, stop and say so.
- English on the pages. Plain words, one idea per chunk. Star glyphs mark parts: ✱ term, ✦ key, ✹ watch out, ✲ SPSS clicks, ✽ slide sentence.

**Numbers**
- Every number on a page must come from a script run on the data. Never type a statistic from memory. Print what you computed.
- p-values keep full precision and show as `.001` or `<.001`. Never round a p to 0.
- t-test: read Levene first. p >= .05 means the equal-variances row, p < .05 means Welch.
- Two-way ANOVA pairs with an empty cell are skipped. Rank x Rank pairs are skipped.

## Honest limits (tell the user if they matter)
- **Pages must match SPSS.** EFA = Principal Axis Factoring + Varimax with Kaiser normalization. Never switch it to PCA, and never use Varimax without Kaiser normalization.
- CFA (11) was run in real AMOS on 22 Dec 2026 and matches the page exactly (chi-square 288.875, df 109, SRMR .0656, all 17 loadings). The one-factor comparison and the SEM (12) are computed in Python with the AMOS formulas, not by AMOS.
- K-means follows the SPSS procedure (starting cases, 10 iterations). It depends on row order: keep the data in the same order as the .sav. Checked against the team's SPSS output: Drawing + Exploratory, k = 4 gives 65 / 30 / 72 / 38.
- The chapter-12 diagram (`ch12` in `templates/teach_template.html`, and the `12` method page in `journey_template.html`) is drawn for the default 3-latent model (Drawing, Immersive, Exploratory + Visited). Changing `SEM_GROUPS` or `SEM_PATHS` recomputes the numbers and the fit table, but the picture needs a hand edit.
- The present page (`journey_template.html`) names its highlighted variables in several places (arrays `T`, `PRIM`, `BA`, `MT`, `PATH`, `OUT`). `config.HIGHLIGHT` changes the numbers and slide sentences, but if you change a highlighted variable, also search the template for the old name and update the labels. The comprehensive page has no such limit: it lets you pick any pair.
- Numbering follows the class guide (01 = crosstab, 02 = describe, 03 = t-test). Soraya's hand sketch numbers some tools differently (1 = median, 2 = t-test, 3 = ANOVA). Keep the guide's numbers.

## Speaker notes (team only)
Both pages have hidden speaker notes: press **N** on a keyboard, or hold the page (or a chapter tile) for 2 seconds on a phone. The comprehensive page shows the same text for the chapter that is open. Same again closes them. No hint appears on the page, keep it that way. Edit the text and the speaker names in `kit/speaker_notes.py`; numbers there come from the data.

## When you change something
1. Edit `kit/config.py` (or a script / template).
2. `bash kit/run_all.sh path/to/file.sav` (must print `CHECK: identical to the class file`), then `python3 kit/check.py` (headless open, must print `errors: none` twice).
3. Look at the pages (Playwright screenshots) for overlaps and clipped labels. Look, do not assume.
4. **Teammate:** stop here and hand over a ZIP, as in `PROMPT.md`. Do not ask for the password. **Soraya only:** `bash kit/encrypt.sh "<password>"`, copy `out/locked/teach.html` and `out/locked/journey.html` to the repo root, commit, push.
5. GitHub Pages needs a minute or two, then a hard refresh.

Common edits with exact steps: `kit/docs/HOW_TO_CHANGE.md`. A ready prompt to paste into a new chat: `PROMPT.md`.
