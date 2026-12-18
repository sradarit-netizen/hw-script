# Data dictionary (data/teamlab_answers.csv)

| Column | Type | Values |
|---|---|---|
| Q1_Visited | nominal, 2 | 0 = No, 1 = Yes (visited the exhibition before) |
| Gender | nominal, 2 | 1 = Male, 2 = Female |
| Education | ordinal, 3 | 1 Senior high · 2 Undergraduate · 3 Graduate |
| Field_group | nominal, 5 | 1 Design & Arts · 2 Engineering & Computing · 3 Business & Finance · 4 Social Sciences & Humanities · 5 Health & Natural Sciences |
| GroupSize | ordinal, 5 | 1 Alone · 2 · 3 · 4 · 5 = 5 and above |
| ExhibitsYear | ordinal, 5 | exhibitions visited per year, 5 = 5 and above |
| TimeAtExhibit | ordinal, 4 | 1 <1 h · 2 1-2 h · 3 2-3 h · 4 3 h+ |
| Rank_Photos, Rank_Family, Rank_Learning, Rank_Topics | ordinal, 4 | each person ranks four reasons 1 (most important) to 4. The four ranks of one person are tied, so Rank x Rank pairs are skipped |
| E01-E17 | scale 1-5 | how much each of 17 exhibits appeals |
| Q18_sec | scale | seconds spent on the form. 2 missing, very skewed (median 265, max 7200) |

Computed in the scripts (not columns):

| Score | = mean of items | Meaning |
|---|---|---|
| Appeal | E01-E17 | overall liking |
| Drawing | E07 E10 E11 E12 | like drawing / make-your-own |
| Exploratory | E14 E15 E16 E17 | like exploring, moving, discovering |
| Abstract | E01 E04 E05 E06 E08 | like abstract / visual art |
| Immersive | E09 E13 | like being inside the work |
| Biological | E02 E03 | like nature / living themes |

The five taste groups come from the EFA (step 02) and are the five latent variables of the CFA. Edit them in `config.py` (`GROUPS`).
