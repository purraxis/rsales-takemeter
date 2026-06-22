# r/sales TakeMeter

TakeMeter is a text classification project for public r/sales posts and comments. The goal is to classify each example by the role it plays in the discussion so sales community content can be sorted into practical advice, personal career context, opinion-based commentary, or requests for help.

## Dataset

The project uses:

`data/takemeter_labeled_examples.csv`

Verified dataset structure:

- Rows: 200
- Columns: `text`, `label`, `notes`
- Labels: 4

Label distribution:

| Label | Count | Description |
|---|---:|---|
| `tactical_advice` | 50 | Concrete sales or career tactics, steps, frameworks, or next actions. |
| `career_experience` | 50 | Personal sales career experience, industry context, compensation, quota, PIP, burnout, or lessons learned from work history. |
| `opinion_rant` | 50 | Complaints, jokes, hot takes, frustration, praise, judgment, or reactions without much reusable guidance. |
| `advice_request` | 50 | Requests for help, input, recommendations, validation, or a decision from the community. |

Rows that were too noisy, too short, or mostly ad/UI text should be excluded instead of labeled as `other`.

## Labeling Rules

Use the following edge-case rules when reviewing or extending the dataset:

1. If a post describes a personal situation but ends by asking for advice, label it `advice_request`.
2. If a comment shares a personal story and then gives clear steps, label it `tactical_advice`.
3. If a comment is mostly a personal story with no clear instruction, label it `career_experience`.
4. If a comment is mostly frustration, sarcasm, or a broad judgment, label it `opinion_rant`.
5. If a row is too noisy to classify reliably, remove it from the dataset.

## Modeling Workflow

1. Validate the CSV schema and label set.
2. Split the reviewed data into training and evaluation sets.
3. Train a baseline text classifier for the four labels.
4. Evaluate on held-out examples using accuracy and per-label precision, recall, and F1.
5. Inspect mistakes by label and update the dataset or labeling guide only when the taxonomy needs clarification.

## Evaluation Results

Evaluation was run on a 30-example test set.

| Model | Accuracy |
|---|---:|
| Groq baseline | 0.7000 |
| Fine-tuned DistilBERT (`distilbert-base-uncased`) | 0.3333 |

Fine-tuning regressed by -0.3667 accuracy points compared with the Groq baseline, which is a 36.67 percentage-point drop.

### Baseline Per-Class Metrics

These metrics came from the Colab output for the Groq baseline.

| Label | Precision | Recall | F1 | Support |
|---|---:|---:|---:|---:|
| `tactical_advice` | 0.71 | 0.62 | 0.67 | 8 |
| `career_experience` | 0.80 | 0.57 | 0.67 | 7 |
| `opinion_rant` | 0.54 | 0.88 | 0.67 | 8 |
| `advice_request` | 1.00 | 0.71 | 0.83 | 7 |
| Macro average | 0.76 | 0.70 | 0.71 | 30 |
| Weighted average | 0.75 | 0.70 | 0.71 | 30 |

### Fine-Tuned DistilBERT Per-Class Metrics

These metrics were calculated from the saved fine-tuned model confusion matrix.

| Label | Precision | Recall | F1 | Support |
|---|---:|---:|---:|---:|
| `tactical_advice` | 0.29 | 0.75 | 0.41 | 8 |
| `career_experience` | 0.25 | 0.14 | 0.18 | 7 |
| `opinion_rant` | 0.00 | 0.00 | 0.00 | 8 |
| `advice_request` | 0.60 | 0.43 | 0.50 | 7 |

### Confusion Matrix

![Fine-tuned model confusion matrix](confusion_matrix.png)

### Wrong Prediction Analysis

The row-level wrong prediction examples were not preserved from Colab in the saved project artifacts. Because of that limitation, the analysis below is based on confusion matrix patterns rather than individual example text.

1. All 8 true `opinion_rant` examples were predicted as `tactical_advice`. This suggests the fine-tuned model over-associated strong claims, reactions, or sales-specific language with actionable advice.
2. Six of 7 true `career_experience` examples were predicted as `tactical_advice`. The model appears to struggle with the difference between someone describing sales experience and someone giving reusable next steps.
3. Three of 7 true `advice_request` examples were predicted as `career_experience`, and 1 was predicted as `tactical_advice`. This suggests that posts describing a personal situation before asking for help may confuse the classifier unless the model learns to prioritize the request for input.

### Final Reflection

The Groq baseline performed substantially better than the fine-tuned DistilBERT model on this small test set. The fine-tuned model reached only 0.3333 accuracy and collapsed heavily toward `tactical_advice`, especially for `opinion_rant` and `career_experience`. This likely reflects the limits of fine-tuning a small transformer on a 200-row dataset, even though the labels are balanced. A stronger next step would be to increase the reviewed training set, inspect row-level mistakes, and try a simpler baseline or a stronger pretrained text classifier before relying on the fine-tuned model.

## AI Usage Disclosure

ChatGPT assisted with extracting visible public r/sales text from screenshots/PDFs and assigning initial labels using the project taxonomy. I reviewed the dataset before training, corrected labels where needed, and removed noisy examples before using the final CSV.
