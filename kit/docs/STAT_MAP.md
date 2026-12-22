# The 13 chapters: question, test, SPSS path, script

| # | Question | Test | SPSS path | Where computed |
|---|---|---|---|---|
| 01 | Are two categories linked? | Chi-square, Cramer's V | Analyze > Descriptive Statistics > Crosstabs | 01_advanced.py (CT) |
| 02 | What is normal? | mean, SD, skew, one-sample t | Analyze > Descriptive Statistics > Descriptives / Frequencies | 00_base.py |
| 03 | Do 2 groups differ on a score? | Independent t-test (Levene first) | Analyze > Compare Means > Independent-Samples T Test | 00_base.py (T) |
| 04 | Do 3+ groups differ? | One-way ANOVA, Tukey, Scheffe | Analyze > Compare Means > One-Way ANOVA | 00_base.py (A) |
| 05 | Do two categories act together? | Two-way ANOVA, interaction | Analyze > General Linear Model > Univariate | 00_base.py (TW) |
| 06 | Do two scores move together? | Pearson r, simple regression | Analyze > Correlate > Bivariate; Regression > Linear | 01_advanced.py (R, SR) |
| 07 | Which scores explain one score? | Multiple regression, VIF | Analyze > Regression > Linear | 01_advanced.py (MR) |
| 08 | Can a category be a predictor? | Dummy-variable regression | Transform > Create Dummy Variables, then Regression | 01_advanced.py (DM) |
| 09 | Is the relation a line or a curve? | Curve estimation | Analyze > Regression > Curve Estimation | 01_advanced.py (CV) |
| 10 | Which items belong together? | EFA: Principal Axis Factoring + Varimax (Kaiser normalization), KMO, Bartlett | Analyze > Dimension Reduction > Factor | 02_efa.py |
| 11 | Do the five groups hold up? | CFA (CFI, RMSEA, SRMR), AVE, CR | AMOS | 03_amos.py (CFA) |
| 12 | Which group pushes which? | SEM paths, indirect effects, bootstrap | AMOS | 03_amos.py (SEM) |
| 13 | Are there types of people? | K-means, then ANOVA by cluster | Analyze > Classify > K-Means Cluster; Compare Means > One-Way ANOVA | 04_kmeans.py |

Chapter numbering follows the class guide (01 = crosstab, 02 = describe, 03 = t-test).
