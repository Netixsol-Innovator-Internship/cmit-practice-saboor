# Recovery log

## 2026-12-29 — Unable to write clean.csv

- Symptom: Running `cleaning.py` raised `PermissionError: [Errno 13]` when opening `clean.csv` for writing.
- Investigation: The file was not marked read-only, but a non-truncating write-open also failed. A file lock was possible.
- Recovery: Generated output in a temporary directory and compared it with the existing file. The files matched byte for byte. A later run wrote 93 records successfully.
- Prevention: Close applications using `clean.csv` before regenerating, or specify a different output filename.
