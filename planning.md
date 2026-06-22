# r/sales TakeMeter Planning

## Project Goal

Build a four-class classifier for r/sales discussion text. The model should identify whether a post or comment is mainly tactical advice, career experience, an opinion/rant, or an advice request.

## Dataset Source

Primary dataset:

`data/takemeter_labeled_examples.csv`

The CSV contains 200 reviewed examples with three columns:

- `text`: the r/sales post or comment text
- `label`: one of the four approved labels
- `notes`: short labeling rationale

Current verified label distribution:

| Label | Count |
|---|---:|
| `tactical_advice` | 50 |
| `career_experience` | 50 |
| `opinion_rant` | 50 |
| `advice_request` | 50 |

## Label Taxonomy

### `tactical_advice`

Use when the text gives concrete sales or career tactics, steps, frameworks, next actions, or practical guidance.

### `career_experience`

Use when the text mainly shares personal sales career experience, industry context, compensation or quota stories, PIP stories, burnout, or lessons learned from work history.

### `opinion_rant`

Use when the text mainly expresses a complaint, joke, hot take, frustration, praise, judgment, or reaction without much reusable guidance.

### `advice_request`

Use when the text mainly asks the community for help, input, recommendations, validation, or a decision.

## Data Quality Plan

1. Confirm every row has non-empty `text`, `label`, and `notes`.
2. Confirm every label is one of the four approved labels.
3. Spot-check examples from each class before training.
4. Remove noisy or unclassifiable examples instead of adding an `other` label.
5. Keep the labeling guide updated when review reveals ambiguous cases.

## Modeling Plan

1. Create a reproducible train/test split.
2. Start with a simple baseline text classifier.
3. Compare predictions against held-out labels.
4. Report accuracy plus per-label precision, recall, and F1.
5. Review confusion patterns, especially between `career_experience` and `advice_request`, or between `tactical_advice` and `career_experience`.

## Evaluation Status

Evaluation has not been run yet. Do not include accuracy, F1, confusion matrix values, or other performance claims until the model has been trained and evaluated on a held-out set.

## AI Usage Disclosure

ChatGPT assisted with extracting visible public r/sales text from screenshots/PDFs and assigning initial labels using the four-label taxonomy. I reviewed the dataset before training, corrected labels where needed, and removed noisy examples before using the final CSV.

