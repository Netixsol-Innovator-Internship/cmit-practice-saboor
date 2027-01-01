# Week 1 — Day 5: Travel Agency Model Comparison

This folder contains the Day 5 model evaluation and presentation materials.

## Files

- `Day5_Travel_Agent_Models.ipynb` — notebook with 20 travel agency questions, 40 model answers, timing and GPU memory measurements, and manual scoring.
- `day5_scoring_reasoning.csv` — the 40 manually scored answers and one-line reasons.
- `day5_speed_memory_comparison.csv` — quality, response speed, throughput and peak GPU memory comparison.
- `day5_recommendation.md` — one-page recommendation with five weak answers and the chosen model's weakness.
- `day5_presentation_notes.md` — presentation notes with the business problem, comparison table, two failures, and good and bad answer examples.

## Run the notebook

1. Upload `Day5_Travel_Agent_Models.ipynb` to Kaggle.
2. In notebook settings, select a GPU accelerator.
3. Run the cells in order from the beginning. The notebook installs the required Transformers and Accelerate packages in its first cell.
4. The notebook generates and saves its answer, timing and memory tables under `/kaggle/working/day4_travel_outputs/`.
5. Manual scores in the scoring cell were entered by the student and should be reviewed against the answers before submission.

## Result

The manual score sheet gives Qwen3.5-4B **37/40**, compared with **31/40** for Qwen3.5-2B. Qwen3.5-4B averaged **2.00/2** in English, **2.00/2** in Roman Urdu and **1.50/2** in Urdu. It was slower in this run: **5.560 seconds** average answer time and **16.119 tokens/second**, compared with Qwen3.5-2B at **3.758 seconds** and **22.039 tokens/second**. The recommendation selects Qwen3.5-4B for answer quality and notes speed as its weakness.

## Submission checklist

- This README explains how to run the notebook and records the final result above.
- The submitted Day5 files were checked before upload; they contain no secret keys, phone numbers or real customer data.
