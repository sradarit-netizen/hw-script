# data/

`teamlab_answers.csv.enc` = the questionnaire (n = 205), answers only: no ID, name, email, timestamp or free text.
It is still encrypted because this repo is public. Ask Soraya for the password, then:

```
openssl enc -d -aes-256-cbc -pbkdf2 -in data/teamlab_answers.csv.enc -out data/teamlab_answers.csv
```

**Never commit the decrypted `teamlab_answers.csv`** (it is in `.gitignore`).

29 columns: 11 category variables, 17 exhibit ratings E01-E17 (1-5), and `Q18_sec` (seconds on the form, 2 missing).
Dictionary: `../docs/DATA_DICTIONARY.md`.

Want to use a different file, such as the original `.sav`? `export TEAMLAB_DATA=path/to/file.sav` before running. Column names must match `config.py`.
