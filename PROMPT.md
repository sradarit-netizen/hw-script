# Edit this project in your own Claude

You need **no password**. You need one file: **`TeamLab_Questionnaire_clean.sav`** (ask Soraya in the group chat).

1. On GitHub: **Code → Download ZIP**. Always download a fresh copy. Do not reuse an old folder.
2. Open a new Claude chat and upload **two files**: the ZIP and the `.sav`.
3. Paste the block below. Change the line marked CHANGE.
4. Send the ZIP Claude gives you back to Soraya. She locks and publishes it.

---

I uploaded two files: the `hw-script` ZIP and our questionnaire `.sav`. Unzip the project and read `CLAUDE.md`, `kit/README.md`, `kit/config.py` and `kit/docs/HOW_TO_CHANGE.md`. This is our NTUT Research Method final (TeamLab questionnaire, n = 205).

**CHANGE:** <describe what you want, for example "add six more crosstabs to page 01 of the present page: Gender × Education, ...">

Work like this:
1. Use the `.sav` I uploaded. Do not decrypt anything and do not ask me for a password.
2. Run `pip install -r kit/requirements.txt`, then `bash kit/run_all.sh <full path to the .sav>` once BEFORE changing anything. It must say `CHECK: identical to the class file`. If it says anything else, stop and tell me.
3. Say in one line what you will do, then start. Edit `kit/config.py` first. Only edit scripts or templates when config cannot do it, and tell me why.
4. Run `bash kit/run_all.sh <path>` and `python3 kit/check.py` again. Print the key numbers you changed so I can compare them with my SPSS output.
5. Screenshot the chapters you touched and fix overlaps or clipped text. Look at the screenshots.
6. Keep every rule in `CLAUDE.md`: numbers must match SPSS, black and white, never swap fonts, no names, emails or IDs, never touch `index.html`.
7. Do not lock, commit or push. Give me one ZIP with: `kit/out/teach.html`, `kit/out/journey.html`, every file in `kit/` that you changed, and a short `CHANGES.md` (what changed, which numbers, what still needs a hand edit). Leave out the `.sav` and `teamlab_answers.csv`.

---

**The two HTML files in that ZIP are not locked and contain everyone's answers.** Send them privately. Never upload them to GitHub or a public link.

## For Soraya: publish a teammate's ZIP
Give the ZIP to Claude and say: "Merge this into hw-script, rebuild, check, lock with `kit/encrypt.sh`, push." Merge one teammate at a time.
