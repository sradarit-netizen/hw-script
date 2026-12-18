# Final project requirements (TA, copied as sent)

1. AMOS Analysis: include all five variable groups in the analysis.
2. K-means Clustering: choose two out of the five variable groups for the clustering analysis.
3. ANOVA Analysis: conduct ANOVA based on the clustering results.
4. Result Interpretation: interpret and explain the actual statistical results.
5. Presentation: prepare presentation slides and a speaking script to explain your analysis and results.

Where each one lives in this kit

| # | Requirement | Page | Script | Edit in |
|---|---|---|---|---|
| 1 | AMOS, all five groups | chapter 11 CFA (star) | 03_amos.py | `GROUPS` |
| 2 | K-means on two groups | chapter 13 run C (star) | 04_kmeans.py | `KMEANS_VARS`, `KMEANS_K` |
| 3 | ANOVA by cluster | chapter 13 "ANOVA by cluster" table | 04_kmeans.py | follows 2 |
| 4 | Interpretation | blue sentence on every present-mode page; "slide sentence" card in comprehensive mode | journey_data.py | `HIGHLIGHT`, and the wording in journey_data.py |
| 5 | Slides + script | not needed: the team presents with the interactive pages instead (decision by Soraya) | | |

Numbers in the pages are computed in Python (semopy for CFA/SEM, scikit-learn for K-means). The TA asked for AMOS: **replace the CFA/SEM numbers with your own AMOS output before submitting**, or say clearly that they were reproduced in Python.
