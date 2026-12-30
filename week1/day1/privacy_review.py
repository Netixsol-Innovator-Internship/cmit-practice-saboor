"""Flag possible identifiers in clean.csv without printing customer text."""

import argparse
import csv
import re

PATTERNS = {
    'email': r'[\w.+-]+@[\w.-]+\.[A-Za-z]{2,}',
    'handle': r'(?<!\w)@[A-Za-z0-9_]+',
    'url': r'https?://|www\.',
    'phone-like': r'(?<!\w)\+?\d[\d ()-]{7,}\d(?!\w)',
    'long number': r'\b\d{6,}\b',
    'street address': r'\b\d{1,6}\s+[A-Za-z ]{2,40}\s+(?:street|road|avenue|lane|drive|st|rd|ave)\b',
    'honorific and name': r'\b(?:Mr|Mrs|Ms|Dr)\.?\s+[A-Z][a-z]+',
    'postcode-like': r'\b[A-Z]{1,2}\d[A-Z\d]?\s?\d[A-Z]{2}\b',
}


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument('file', nargs='?', default='clean.csv')
    args = parser.parse_args()
    with open(args.file, encoding='utf-8', newline='') as file:
        rows = list(csv.DictReader(file))
    print(f'Records reviewed: {len(rows)}')
    for label, pattern in PATTERNS.items():
        matches = [i for i, row in enumerate(rows, 2)
                   if re.search(pattern, row['text'], re.I)]
        print(f'{label}: {len(matches)} candidate records {matches}')
    print('Regex checks cannot rule out names or other identifying context.')


if __name__ == '__main__':
    main()
