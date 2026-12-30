# Privacy review

Reviewed the 93 cleaned message texts locally. Some contained names, staff signatures and a serial number despite the initial pattern checks.

Added contextual redaction for common greetings, direct addresses, signatures and alphanumeric identifiers. Added tests for name and serial redaction. These rules can also redact non-personal words and cannot detect every identifying detail.

The regenerated `clean-reviewed.csv` passed the pattern checks with zero matches. All 13 unit tests passed.

After the file was unlocked, `clean.csv` was regenerated and verified byte-for-byte against `clean-reviewed.csv`. Its pattern checks passed with zero matches. The duplicate review output is ignored by Git.

Free-text context can still identify people. Apply the relevant data policy before sharing the output. Keep `sample.csv` out of Git.
