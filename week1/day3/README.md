# Week 1 — Day 3

Qwen3.5-2B and Qwen3.5-4B were compared on ten business questions in English, Roman Urdu and Urdu using a Kaggle Tesla T4.

## Files

- `Qwen_Week1_Completed.ipynb` contains Tasks 1–8, saved answers and displayed tables.
- `assignment_outputs/task4_answers.csv` contains 20 benchmark answers.
- `assignment_outputs/task5_speed_memory.csv` and `task5_answers_with_metrics.csv` contain timing and GPU allocation measurements.
- `assignment_outputs/task6_temperature.csv` and `task6_comparison.csv` contain the low and high temperature experiments.
- `assignment_outputs/task7_recovery_log.csv` and `task7_recovery_log.json` record the recovery exercise.
- `assignment_outputs/task8_prospects.csv` lists ten businesses and public contact details.

## Results

| Model | Mean generation time | Peak allocated GPU memory |
| --- | ---: | ---: |
| Qwen3.5-2B | 7.643 s | 4.160 GiB |
| Qwen3.5-4B | 10.391 s | 8.533 GiB |

Timing excludes model loading and tokenization. Memory is PyTorch allocated GPU memory. The recovery exercise simulates a missing output directory because no specific instructor fault was supplied. Contact details should be checked before outreach.

## Run on Kaggle

Enable GPU and internet in notebook settings, then run all cells. The notebook installs Transformers and Accelerate and downloads the model checkpoints. Outputs are written to `/kaggle/working/assignment_outputs`.

[Saved Kaggle notebook](https://www.kaggle.com/code/saboorali123/notebookb08dda8113?scriptVersionId=390459769)
