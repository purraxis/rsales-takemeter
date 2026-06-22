# Codex next steps for AI201 TakeMeter r/sales dataset

Files in this resource pack:

- `takemeter_labeled_examples.csv`: copy this into your repo as `data/takemeter_labeled_examples.csv`.
- `takemeter_labeled_examples_balanced_with_sources.csv`: same 200 rows with source PDF/page for audit.
- `takemeter_labeled_examples_with_sources.csv`: larger extracted pool before balancing, useful if you want to swap rows.
- `rsales_labeling_guide.md`: taxonomy, edge-case rules, and AI disclosure draft.

## Run next

```bash
cp takemeter_labeled_examples.csv data/takemeter_labeled_examples.csv
python3 scripts/validate_dataset.py
```

## Required labels

- `tactical_advice`
- `career_experience`
- `opinion_rant`
- `advice_request`

Dataset size: 200 rows. Label distribution: {'tactical_advice': 50, 'career_experience': 50, 'opinion_rant': 50, 'advice_request': 50}.

## Review warning

This is an AI-assisted initial labeled dataset from screenshot/PDF text. Spot-check at least 20-30 rows before training, and correct any row where the label does not match the taxonomy.
