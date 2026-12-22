# Prompt to paste into a new Claude chat

How to use
1. Open a new Claude chat (a Project is best), or Claude Code in a clone of this repo.
2. Give it this repo (clone it, or attach the zip). `CLAUDE.md` holds all the context.
3. Decrypt the data (`kit/data/README.md`, ask Soraya for the password).
4. Paste the block below and replace the line marked CHANGE.

---

Read `CLAUDE.md`, then `kit/README.md`, `kit/config.py` and `kit/docs/HOW_TO_CHANGE.md`. This is our NTUT Research Method final (TeamLab questionnaire, n = 205). The pages are rebuilt by the scripts in `kit/`.

**CHANGE:** <describe what you want, for example "use Drawing and Exploratory for K-means with k = 3", or "add a path from Gender to Immersive in the SEM", or "highlight Field and Education in the crosstab on the present page">

Work like this:
1. Say in one line what you will do, then start. Do not ask me to approve a plan.
2. Edit `kit/config.py` first. Only edit scripts or templates when config cannot do it, and tell me why.
3. Run `bash kit/run_all.sh` and `python3 kit/check.py`. Print the key numbers you changed.
4. Open the pages in Playwright, screenshot the chapters you touched and fix overlaps or clipped text. Look at the screenshots.
5. Keep every rule in `CLAUDE.md`: black and white, never swap fonts, no names, emails or IDs anywhere, every number computed from the data, never touch `index.html`.
6. Tell me plainly what the AMOS numbers are (Python with the AMOS formulas, not AMOS itself) and anything that still needs a hand edit (for example the chapter-12 diagram).
7. When it is done, lock with `kit/encrypt.sh`, but wait for me to give you the password. Do not push the unlocked pages, the decrypted CSV, or any file with per-person rows.
