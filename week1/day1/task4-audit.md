# Task 4 — sample.csv audit

Inspected 93 records across 7 columns. Counts apply only to this sample.

## Findings

- Text contains Twitter handles in 92 records. Review for privacy and replace consistently if required.
- 26 records contain URLs. Review for identifying information before retaining them.
- One record matches a phone-like pattern. Review for false positives and redact if sensitive.
- Eight records contain HTML entities, and eight contain repeated whitespace. Decode entities and normalize whitespace as appropriate.
- Two records contain embedded line breaks. Decide whether to normalize them for the output format.
- `author_id` contains 49 numeric values and 44 handle-shaped values. Preserve as strings and document the mixed representation.
- Seven `response_tweet_id` fields contain multiple IDs. Preserve or parse these as lists consistently.
- `response_tweet_id` is empty in 28 records and `in_response_to_tweet_id` in 25. These may be legitimate conversation endpoints.
- Two reply references and six individual response references point outside this sample. Missing referenced records may reflect sampling.

## Checks with no detected faults

No exact duplicate rows, duplicate tweet IDs, invalid dates, weekday mismatches, or empty required text/date fields were found. All dates matched `%a %b %d %H:%M:%S %z %Y`. No email pattern was detected. The phone pattern is heuristic.

Run `python audit_data.py` using the project virtual environment to repeat the audit. Record numbers in its output count CSV records including the header, not physical lines.
