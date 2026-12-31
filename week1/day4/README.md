# Week 1 — Day 4: Travel Agency Model Evaluation

This folder contains the Day 4 notebook and assignment materials for comparing
Qwen3.5-2B and Qwen3.5-4B on travel-agency questions.

## Files

- `Day4_Travel_Models.ipynb` contains the notebook, saved model answers, speed and GPU memory output, and the scoring and capstone sections.
- `Day4_Section5_Manual_Review.csv` contains the 40 recorded answers, scores, and reasons.
- `Day4_Section6_Failures.csv` records five selected answers for review.
- `Day4_Business_Introduction_Messages.md` contains the three outreach drafts.
- `Day4_Outreach_Sent_Emails.md` records the three sent emails.
- `Travel_Interview_Practice_Notes.md` is explicitly an imaginary practice interview, not a real business interview.
- `Day4_Capstone_Notes.md` summarizes the model run and proposed project.

## Recorded comparison

The saved run used a Tesla T4 GPU, FP16 weights, greedy decoding, and a 150-token
limit. The notebook reports 20 answers per model, mean generation times of 6.748
seconds for Qwen3.5-2B and 9.149 seconds for Qwen3.5-4B, and peak allocated GPU
memory of 4.160 GiB and 8.533 GiB respectively.

The score CSV totals 32/40 for each model. Its reason column uses generic scoring
guide phrases. Review the answers and replace those with your own specific reasons
before presenting the scores as a completed manual evaluation.

The failure CSV currently labels each selected answer “Non relevant” without a
specific explanation or evidence. Complete those notes after reviewing the full
answers. The real owner or manager interview is also still pending.
