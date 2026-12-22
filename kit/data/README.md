# data/

**Teammates: you do not need the password.** Use the class file `TeamLab_Questionnaire_clean.sav`:

```
bash kit/run_all.sh path/to/TeamLab_Questionnaire_clean.sav
```

`prepare_data.py` keeps the 29 answer columns (11 category variables, 17 exhibit ratings E01-E17, `Q18_sec`), drops everything else, and writes `teamlab_answers.csv` here. Git ignores it. **Never commit it.** Dictionary: `../docs/DATA_DICTIONARY.md`.

`teamlab_answers.csv.enc` is Soraya's encrypted backup of the same answers.
