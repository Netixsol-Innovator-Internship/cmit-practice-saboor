"""Inspect sample.csv without printing customer messages or identifiers."""

import csv
import re
from collections import Counter
from datetime import datetime


def main():
    with open('sample.csv', encoding='utf-8-sig', newline='') as file:
        reader = csv.DictReader(file)
        rows = list(reader)
        print('Columns:', reader.fieldnames)
    print('Rows:', len(rows))
    print('Exact duplicate rows:', len(rows) - len({tuple(r.values()) for r in rows}))
    print('Duplicate tweet IDs:', len(rows) - len({r['tweet_id'] for r in rows}))
    print('Missing fields:', {c: sum(not r[c].strip() for r in rows) for c in rows[0]})
    print('Inbound values:', dict(Counter(r['inbound'] for r in rows)))
    for column in ('author_id', 'response_tweet_id', 'in_response_to_tweet_id'):
        def kind(value):
            if not value:
                return 'empty'
            if value.isdigit():
                return 'numeric'
            if re.fullmatch(r'\d+(?:\s*,\s*\d+)+', value):
                return 'multiple numeric IDs'
            return 'other'
        print(column, dict(Counter(kind(r[column]) for r in rows)))
    invalid_dates = []
    weekday_mismatches = []
    for i, row in enumerate(rows, 2):
        try:
            date = datetime.strptime(row['created_at'], '%a %b %d %H:%M:%S %z %Y')
            if date.strftime('%a') != row['created_at'][:3]:
                weekday_mismatches.append(i)
        except ValueError:
            invalid_dates.append(i)
    print('Invalid dates at rows:', invalid_dates)
    print('Weekday mismatches at rows:', weekday_mismatches)
    patterns = {
        'email': r'[\w.+-]+@[\w.-]+\.[A-Za-z]{2,}',
        'phone-like': r'(?<!\w)\+?\d[\d ()-]{7,}\d(?!\w)',
        'handle': r'(?<!\w)@[A-Za-z0-9_]+',
        'URL': r'https?://',
        'HTML entity': r'&(?:amp|lt|gt|quot|#\d+);',
        'newline': r'[\r\n]',
        'repeated whitespace': r'\s{2,}',
    }
    for label, pattern in patterns.items():
        print(label, 'rows:', [i for i, r in enumerate(rows, 2) if re.search(pattern, r['text'], re.I)])


if __name__ == '__main__':
    main()
