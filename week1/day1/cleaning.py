"""Clean the local customer-message sample without modifying the source."""

import argparse
import csv
import html
import json
import re
import unicodedata
from datetime import datetime, timezone
from pathlib import Path

FIELDS = ('tweet_id', 'author_id', 'inbound', 'created_at', 'text',
          'response_tweet_id', 'in_response_to_tweet_id')


def clean_text(text):
    text = html.unescape(text)
    text = re.sub(r'https?://[^\s<>]+|www\.[^\s<>]+', '[URL]', text, flags=re.I)
    text = re.sub(r'[\w.+-]+@[\w.-]+\.[A-Za-z]{2,}', '[EMAIL]', text)
    text = re.sub(r'(?<!\w)\+?\d[\d ()-]{7,}\d(?!\w)', '[PHONE]', text)
    text = re.sub(r'(?<!\w)@[A-Za-z0-9_]+', '[HANDLE]', text)
    # Redact names in common greetings, direct addresses and signatures.
    text = re.sub(r'\b(Hi|Hello|Hey)\s+[A-Z][a-z]{1,}\b', r'\1 [NAME]', text)
    text = re.sub(r',\s*[A-Z][a-z]{1,}\b', ', [NAME]', text)
    text = re.sub(r'\b(for|help)\s+[A-Z][a-z]{1,}\b', r'\1 [NAME]', text)
    text = re.sub(r'(?:\^|/)\s*[A-Z][A-Za-z]{1,}\b', '[SIGNATURE]', text)
    text = re.sub(r'[-–]\s*[A-Z][a-z]{1,}\b(?=\s*(?:$|\d+/\d+))', '[SIGNATURE]', text)
    text = re.sub(r'[-–]\s*[A-Z]{2,3}\b(?=\s*(?:$|\d+/\d+))', '[SIGNATURE]', text)
    text = re.sub(r'(?<=[.!?])\s+[A-Z][a-z]{1,}\b(?=\s*(?:$|\d+/\d+))', ' [NAME]', text)
    text = re.sub(r'\b(?=[A-Z0-9]{6,}\b)(?=[A-Z0-9]*[A-Z])(?=[A-Z0-9]*\d)[A-Z0-9]+\b', '[ID]', text)
    text = re.sub(r'[\x00-\x08\x0b\x0c\x0e-\x1f\x7f]', '', text)
    return unicodedata.normalize('NFC', ' '.join(text.split()))


def clean_date(value):
    date = datetime.strptime(value.strip(), '%a %b %d %H:%M:%S %z %Y')
    return date.astimezone(timezone.utc).isoformat().replace('+00:00', 'Z')


def parse_responses(value):
    if not value.strip():
        return []
    ids = [part.strip() for part in value.split(',')]
    if not all(part.isdigit() for part in ids):
        raise ValueError('Invalid response ID list')
    return list(dict.fromkeys(ids))


def clean_rows(rows):
    tweets, authors = {}, {}

    def anonymous(value, mapping, prefix):
        if not value:
            return ''
        if value not in mapping:
            mapping[value] = f'{prefix}{len(mapping) + 1:06d}'
        return mapping[value]

    result, seen = [], {}
    for row in rows:
        tweet = row['tweet_id'].strip()
        if not tweet.isdigit():
            raise ValueError('Invalid tweet ID')
        if tweet in seen:
            if row != seen[tweet]:
                raise ValueError('Conflicting rows for the same tweet ID')
            continue
        seen[tweet] = row
        inbound = row['inbound'].strip().lower()
        if inbound not in ('true', 'false'):
            raise ValueError('Invalid inbound value')
        responses = [anonymous(v, tweets, 't') for v in parse_responses(row['response_tweet_id'])]
        reply = row['in_response_to_tweet_id'].strip()
        if reply and not reply.isdigit():
            raise ValueError('Invalid reply ID')
        result.append({
            'tweet_id': anonymous(tweet, tweets, 't'),
            'author_id': anonymous(row['author_id'].strip(), authors, 'a'),
            'inbound': inbound,
            'created_at': clean_date(row['created_at']),
            'text': clean_text(row['text']),
            'response_tweet_id': json.dumps(responses, separators=(',', ':')),
            'in_response_to_tweet_id': anonymous(reply, tweets, 't'),
        })
    return result


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument('source', nargs='?', default='sample.csv')
    parser.add_argument('output', nargs='?', default='clean.csv')
    args = parser.parse_args()
    if Path(args.source).resolve() == Path(args.output).resolve():
        parser.error('Source and output must be different files')
    with open(args.source, encoding='utf-8-sig', newline='') as source:
        reader = csv.DictReader(source)
        if not reader.fieldnames or not set(FIELDS).issubset(reader.fieldnames):
            parser.error('Source is missing required columns')
        rows = clean_rows(reader)
    with open(args.output, 'w', encoding='utf-8', newline='') as output:
        writer = csv.DictWriter(output, fieldnames=FIELDS)
        writer.writeheader()
        writer.writerows(rows)
    print(f'Wrote {len(rows)} records to {args.output}')


if __name__ == '__main__':
    main()
