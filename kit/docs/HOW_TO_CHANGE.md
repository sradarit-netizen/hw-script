# How to change things

Always: edit, `bash run_all.sh`, `python3 check.py`, look at the pages, then lock and push (see `../../CLAUDE.md`).

## Change the crosstab variables
- **Comprehensive page:** nothing to edit. Chapter 01 has a variable picker for every pair in `XA`. To add or remove a variable, change `XA` (and `X2` / `X3`) and `LABELS` in `config.py`, then rebuild.
- **Present page** (the one highlighted pair): `HIGHLIGHT['crosstab']` in `config.py`. The first variable must have 2 levels. Then search `templates/journey_template.html` for `'Gender'` and `'Field'` and update the labels in the `T` array and `PRIM`.

## Change the AMOS model
All in `config.py`:
- `GROUPS`: which exhibit items form each latent factor. The CFA (chapter 11) uses every group.
- `SEM_GROUPS`: which groups are latent variables in the SEM (chapter 12).
- `SEM_PATHS`: arrows as `(from, to)`. A name that is not a group (like `Q1_Visited`) is an observed predictor.
- `SEM_BOOT`: bootstrap draws for the indirect effects (2000 is about 2 minutes; use 20 to test).

Run `python3 03_amos.py` and read the printed fit (CFI, RMSEA). Then run `05_build.py`. The fit table and path table update. The **chapter-12 picture does not** when you add or remove latents; edit `ch12` in `templates/teach_template.html`. Do not hide a bad fit: CFI under .90 or RMSEA over .08 should be said on the slide.

## Change the K-means pair or k
`KMEANS_VARS = ['Drawing','Exploratory']` (any two of the five) and `KMEANS_K` in `config.py`. `04_kmeans.py` also stores a silhouette score for every pair and k in `KM.pairsil` (best first) to help choose. Cluster names are made from the pair (`Low on both`, `<A> fans`, `<B> fans`, `Fans of both` for k = 4). The ANOVA by cluster is rebuilt automatically, and variables used to cluster are marked "used to cluster" because their p is significant by construction.

## Change which result the present page highlights
`HIGHLIGHT` in `config.py` (see the comments there). Then edit the sentences in `journey_data.py` if the wording no longer fits.

## Add or change a slide sentence
They are the `s01`-`s13` lines in `journey_data.py`. Numbers come from the data dict `d`; keep it that way.

## Use new data
Replace `data/teamlab_answers.csv` (same columns) or set `TEAMLAB_DATA` to a `.sav`. Check `GROUPS` still matches the item numbers. Rebuild. Every sentence and table recomputes. Read them: the prose assumes nothing about the direction of an effect, but check it.

## Change the look
Style lives in the `<style>` block at the top of each template. Keep the rules in `CLAUDE.md` (fonts, B/W, sharp corners).
