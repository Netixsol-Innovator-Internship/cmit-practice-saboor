# Day 1

## Progress

- Task 1: Created private repository https://github.com/Muhammad-Saboor-Ali/cmit-practice.
- Task 2: Created `.venv` with Python 3.12.10. `setup_check.py` passed in the virtual environment and `pip check` reported no broken requirements. Setup screenshot was taken by the user; its saved location is unconfirmed.
- Task 3: Pending. Kaggle reported that the account is too new to use the accelerator. Retry when eligible and capture `nvidia-smi` output.

## Next work

- Task 4: Inspect the dataset and list every fault found.
- Dataset: https://www.kaggle.com/datasets/thoughtvector/customer-support-on-twitter
- Task 5: Clean the data and write tests.
- Task 6: Introduce a day/month swap in the date rule, write a test that catches it, then fix it.
- Task 7: Add a cleaning rule and test it.
- Task 8: Push deliverables to the private repository. Keep raw customer messages and personal data out of Git.

## Task 6 — Date mutation test

- Temporarily swapped the parsed month and day in `clean_date`.
- `test_date_day_and_month` failed as expected. It received `2017-11-10` instead of `2017-10-11`.
- Removed the swap and reran `python -m unittest -v`. All 10 tests passed.

## Task 7 — Unicode normalization

- Added NFC normalization to `clean_text` so equivalent Unicode sequences use a consistent form.
- Added `test_unicode_normalization` covering composed and decomposed characters.
- All 11 tests passed and `clean.csv` was regenerated with 93 records.

## Review and evidence

- Saved the successful setup check screenshot as `setup-check.png`.
- Recorded the write-permission issue in `recovery-log.md`.
- Ran pattern-based checks documented in `privacy-review.md`. Free-text identifying context still needs review before pushing.
- Reviewed message text and added contextual name, signature and identifier redaction. All 13 tests passed. See `privacy-review.md` for the locked output file and regeneration steps.
