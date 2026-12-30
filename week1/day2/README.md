# Day 2 · Multilingual token experiment

This assignment compares English, Roman Urdu and Urdu script using two tokenizer families associated with GPT-4 and GPT-4o. The business example is a small online stationery shop.

## Reproduce

Create a Python 3.12 virtual environment and install the dependencies.

```powershell
python -m venv .venv
.\.venv\Scripts\python.exe -m pip install -r requirements.txt
.\.venv\Scripts\python.exe experiment.py
.\.venv\Scripts\python.exe experiment.py --predict
```

The first run downloads tokenizer vocabularies. The prediction run also downloads DistilGPT2 from Hugging Face and runs it on CPU. Internet access and sufficient disk space are required. Model files and the virtual environment are excluded from Git.

## Files

- `my_token_counts.csv` contains 10 practice sentence triples and 10 shop sentence triples.
- `spelling_comparison.md` compares three Roman Urdu spellings for each of four words.
- `next_word_predictions.md` lists five ranked single-token word candidates for each of three prompts.
- `daily_calculation.md` estimates incoming tokens for 200 shop messages.
- `day2.md` summarizes the findings.
- `results/` contains machine-readable supporting results.
- `experiment.py` generates the measurements.

The assignment text did not include the instructor's ten sample sentences. The practice set is an original substitute and can be replaced in `PRACTICE` before rerunning. Translations are approximate equivalents, and punctuation and common English loanwords are retained where natural.

## Measurement notes

Counts are for the exact text in the CSV, including spaces, digits and punctuation. They exclude chat formatting, system prompts and generated responses. The model names identify tiktoken's text encoding mappings, not API calls to those models. DistilGPT2 supplies the prediction probabilities independently. Tokenization and probabilities depend on the model and input formatting.
