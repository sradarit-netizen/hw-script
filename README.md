# hw-script

| File | What |
|---|---|
| `index.html` | Phone rehearsal page |
| `teach.html` | TeamLab **comprehensive** study page, chapters 01-13 (password-protected) |
| `journey.html` | TeamLab **present** page: universe, tools, SPSS-style method pages (password-protected) |
| `CLAUDE.md` | Context for Claude (or a human) who wants to edit the project. Read first. |
| `PROMPT.md` | Prompt to paste into a new chat to make changes |
| `kit/` | Scripts, templates, config, encrypted data and docs to rebuild both pages |

To change a variable, the K-means pair or the AMOS model: clone this repo, decrypt the data (`kit/data/README.md`), edit `kit/config.py`, run `bash kit/run_all.sh`. Full steps in `kit/README.md`.
