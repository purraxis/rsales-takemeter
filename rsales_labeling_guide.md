# r/sales TakeMeter Labeling Guide

## Project framing
Community: r/sales

Task: classify public r/sales posts/comments by discourse type.

## Labels

| Label | Definition | Use when |
|---|---|---|
| `tactical_advice` | The text gives concrete sales/career tactics, steps, frameworks, or next actions. | It tells someone what to do, how to do it, what to try, or how to think through a sales/career problem. |
| `career_experience` | The text mainly shares personal sales career experience, industry context, compensation/quota/PIP stories, burnout, or lessons learned from work history. | It is grounded in the writer's own job history or observed industry experience. |
| `opinion_rant` | The text mainly expresses a complaint, joke, hot take, frustration, praise, judgment, or reaction without much reusable guidance. | It reacts, vents, mocks, or makes a broad claim without concrete steps. |
| `advice_request` | The text mainly asks the community for help, input, recommendations, validation, or a decision. | It is framed as a question or request for suggestions/feedback. |

## Edge-case rules

1. If a post describes a personal situation but ends by asking for advice, label it `advice_request`.
2. If a comment shares a personal story and then gives clear steps, label it `tactical_advice`.
3. If a comment is mostly a personal story with no clear instruction, label it `career_experience`.
4. If a comment is mostly frustration, sarcasm, or a broad judgment, label it `opinion_rant`.
5. If a row is too noisy, too short, or contains ad/UI text, delete it instead of creating an `other` label.

## Dataset created
Generated file: `data/takemeter_labeled_examples.csv`
Rows created: 200

Label distribution: {'tactical_advice': 50, 'career_experience': 50, 'opinion_rant': 50, 'advice_request': 50}

## AI usage disclosure draft
ChatGPT assisted with extracting visible public r/sales text from screenshots/PDFs and assigning initial labels using the label taxonomy above. I reviewed the generated dataset, corrected labels where needed, removed noisy rows, and used the final reviewed CSV for training and evaluation.
