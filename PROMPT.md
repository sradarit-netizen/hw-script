# Super prompt — continue the TeamLab "Teach" page to all 13 SPSS chapters

How to use (for a teammate):
1. Open a new Claude chat (a Project is best).
2. Attach: `teach-template.html` (from this repo), the class SPSS guide (the "Statistics Series: SPSS weeks 11–16" doc, or its PDF), and the latest `TeamLab_Questionnaire_clean.sav`.
3. Paste everything under the line below.
4. Never commit the .sav or any file with per-person rows to this public repo. Encrypt the finished page (see the end) before pushing.

---

## PASTE FROM HERE

You are helping me finish a black-and-white, interactive study page for our NTUT Research Method final (SPSS, TeamLab 2026 questionnaire, n = 205). One teammate already built chapters 00, 02, 03, 04, 05 and 99. I need the rest of the 13 chapters built in the SAME style, from the SAME template, with the SAME logic. The page is for teaching a classmate: data first, text only as annotation.

### Files I attached
- `teach-template.html`: the working page. `__DATA__` is replaced by one JSON object. Read it fully before changing anything. Keep its helpers (el, tx, tog, pin, side, foot, matrix, strip, why, twKey), its chapter list `CH`, and its ch00/ch02/ch03/ch04/ch05/ch99 functions as the pattern to copy.
- The class SPSS guide: the source of truth for what each chapter means. Chapter titles and numbers come from it, not from your memory.
- `TeamLab_Questionnaire_clean.sav`: the data. Use only this file for numbers.

### The 13 chapters (names from the guide, check them there)
01 Crosstab · 02 Descriptive · 03 t-test · 04 One-way ANOVA · 05 Two-way ANOVA · 06–09 correlation/regression family (simple regression, multiple regression, dummy variables, and whatever the guide lists in those slots) · 10 EFA · 11 CFA · 12 SEM · 13 K-means.
Already done: 00 overview, 02, 03, 04, 05, 99 atlas. To build: 01, 06, 07, 08, 09, 10, 11, 12, 13, then extend 00 and 99 to cover them. If the guide's list differs from this one, the guide wins; tell me where.

### Rules that must hold on every page
Style (bw-study-print):
- Black and white only. The one exception is the red `#FF2A1F`, used only for "the test says this is real" (p < .05, or the group found).
- Sharp corners, one line weight (2px), dotted 4mm grid, no gradients, no shadows, no colour emoji.
- Fonts: Instrument Serif (headlines), Geist (body), Geist Mono (labels). Never swap in another font.
- Star glyphs as scan anchors: ✱ term · ✦ key · ✹ watch out · ✲ SPSS clicks · ✽ on the slide · ✧ discuss · ✻ question.
- English only, plain words, one idea per chunk, short sentences.

Teaching logic (each chapter page, in this order):
1. **WHY THESE VARIABLES** box (function `why`): X → Y, what type each variable must be, the ✦ conditions that make this test valid, and a dashed ✹ NOT HERE card saying which variables belong to another chapter.
2. **L1 map**: one matrix of every valid X × every valid Y, black cell = significant, click opens L2. Include ALL valid variables, do not pick favourites.
3. **L2 chart** of the actual data (not a decoration), with 4 pins: WHAT IT IS · THE NUMBER · WHAT IT MEANS · LEADS TO.
4. An iron rule (black box), a ✹ multiple-testing warning (many rows means some red by luck), ✲ SPSS clicks, ✽ one sentence for the slide.
5. Say what the colour red does and what the viewer should look at.

Data and numbers:
- Every number comes from the attached .sav, computed in code, never typed from memory. Print what you computed.
- Axes for 1–5 ratings run the full 1–5 so "3 = middle" is visible.
- p-values are stored at full precision and shown as `.001`, `<.001`; never round a p to 0.
- t-test: read Levene first. p ≥ .05 → equal variances row; p < .05 → Welch row.
- Two-way designs with an empty cell are dropped. Rank × Rank pairs are dropped (ranks of one person are tied together).
- Exhibit labels E01–E17: code in its own column, name cut to about 20 characters with `…`.
- Excluded from the page: emails, names, IDs, the Referrer column, and tiny-group columns such as raw Field. Rows of people must not contain anyone's identity.

### How to work
1. Say in one line what you will build, then start. Do not ask me to approve a plan.
2. Compute the stats for each new chapter in Python (pyreadstat, scipy, statsmodels; factor_analyzer / sklearn for EFA and K-means). For CFA and SEM, say plainly if the .sav alone cannot give AMOS-style fit indices, and show what you can compute honestly (e.g. correlation / loadings from EFA) instead of faking fit numbers.
3. Add one chapter at a time to the template (`CH` list, a `chNN(h)` function, the data in the JSON). After each chapter, render with Playwright, look at the screenshot, and fix overlaps and clipped labels before moving on.
4. Extend 00 Overview (the funnel) and 99 Data atlas so the new chapters appear: for the atlas, one view per chapter, same rules (black/grey = data, red = only what is real, a "RED =" box, a "Look for" card with a ✧ DISCUSS question).
5. Deliver one `teach.html` that works offline except for the fonts, and say which numbers to double-check.

### Finish: password-protect before it goes on GitHub
The data inside the page includes per-person answers, so the file in a public repo must be encrypted:
```
npm i staticrypt
npx staticrypt teach.html -p "<a long password>" --short -d out
```
Test one wrong and one right password, then upload `out/teach.html`. Never upload the unencrypted file.

## END OF PROMPT
