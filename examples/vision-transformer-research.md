# Worked example: research plan and ledger start for a CV explainer

## User request

> Topic approved: "How do Vision Transformers see an image?" for my computer vision channel, 12 minutes,
> beginners who know what a CNN is. Do the research.

## Step 1: research plan (shown for the research-direction gate)

Key questions
1. Q1 How does a ViT turn an image into tokens (patches, embeddings, position)?
2. Q2 What does self-attention compute between patches, in plain terms?
3. Q3 How does a ViT differ from a CNN in built-in assumptions (inductive bias)?
4. Q4 When do ViTs beat CNNs and when not (data scale, compute)? With dates.
5. Q5 What do attention maps show, and what are their known limits as explanations?
6. Q6 Which later variants changed the recipe (hierarchical, data-efficient training)?

Misconceptions to test
- "Attention maps show exactly what the model looks at."
- "Transformers replaced CNNs everywhere."

Source plan
- Q1–Q4: the original ViT paper (arXiv) and its conference version; a recent survey paper.
- Q5: papers that evaluate attention-as-explanation (Semantic Scholar "cited by" search).
- Q6: original papers of 2–3 variants; official repositories for configs.
- YouTube: 4 videos (top-viewed explainer, a recent one, a lecture by a researcher, a code walkthrough).

Gate: "These are the six questions the video will answer. Add or drop any?"

## Step 6: ledger rows (format illustration)

The rows below show the format only. Values in angle brackets are placeholders that the skill fills from
pages it actually opened; nothing here is a real citation.

| id | Q | claim | evidence | source URL | pub date | quote | tier | confidence | status | accessed | notes |
|---|---|---|---|---|---|---|---|---|---|---|---|
| C01 | Q1 | A ViT splits an image into fixed-size patches and embeds each as a token | method section, figure 1 | `<arXiv URL of the ViT paper>` | `<yyyy-mm>` | "`<verbatim sentence from the method section>`" | 1 | high | verified | 2026-12-14 | |
| C02 | Q4 | ViTs need large pre-training data to match strong CNNs | results table | `<same paper>` | `<yyyy-mm>` | "`<verbatim>`" | 1 | high | verified | 2026-12-14 | scope: the paper's datasets and date |
| C03a | Q5 | Attention maps are a faithful explanation of predictions | claim made in video V02 at 04:10 | `<video URL>` | `<date>` | "`<≤15 words>`" | 4 | low | to-verify | 2026-12-14 | lead only |
| C03b | Q5 | Attention weights alone can be misleading as explanations | evaluation paper | `<paper URL>` | `<date>` | "`<verbatim>`" | 1 | `<set after reading>` | to-verify | 2026-12-14 | conflicts with C03a |

## Video analysis excerpt (V02, format illustration)

- Hook: opens on a cat photo breaking into a grid; first payoff at about 0:20.
- Strength: the patch-grid visual is clear.
- Weakness: presents attention maps as proof of "what the model sees" (logged as C03a, to verify).
- Gap we fill: show where attention maps mislead, with the evaluation literature.
