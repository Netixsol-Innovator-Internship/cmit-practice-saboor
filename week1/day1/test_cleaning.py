import json
import unittest

from cleaning import clean_date, clean_rows, clean_text, parse_responses


def row(**changes):
    value = dict(tweet_id='100', author_id='123', inbound='True',
                 created_at='Wed Oct 11 06:55:44 +0000 2017', text=' Hello  world ',
                 response_tweet_id='', in_response_to_tweet_id='')
    value.update(changes)
    return value


class CleaningTests(unittest.TestCase):
    def test_text_redaction(self):
        text = clean_text('Contact test@example.com @test https://example.com 555-123-4567')
        self.assertEqual(text, 'Contact [EMAIL] [HANDLE] [URL] [PHONE]')

    def test_html_and_whitespace(self):
        self.assertEqual(clean_text(' Hi &amp;   bye\nthere '), 'Hi & bye there')

    def test_unicode_normalization(self):
        self.assertEqual(clean_text('Cafe\u0301'), 'Caf\u00e9')
        self.assertEqual(clean_text('Caf\u00e9'), 'Caf\u00e9')

    def test_name_and_signature_redaction(self):
        self.assertEqual(clean_text('Hi Alice, we can help Bob. - Jane'),
                         'Hi [NAME], we can help [NAME]. [SIGNATURE]')

    def test_serial_redaction(self):
        self.assertEqual(clean_text('Serial# AB12345CD'), 'Serial# [ID]')

    def test_date_day_and_month(self):
        self.assertEqual(clean_date('Wed Oct 11 06:55:44 +0000 2017'),
                         '2017-10-11T06:55:44Z')

    def test_date_timezone(self):
        self.assertEqual(clean_date('Wed Oct 11 06:55:44 +0200 2017'),
                         '2017-10-11T04:55:44Z')

    def test_invalid_date_rejected(self):
        with self.assertRaises(ValueError):
            clean_date('invalid')

    def test_references_are_consistent(self):
        result = clean_rows([row(response_tweet_id='200, 200'),
                             row(tweet_id='200', in_response_to_tweet_id='100')])
        self.assertEqual(json.loads(result[0]['response_tweet_id']), [result[1]['tweet_id']])
        self.assertEqual(result[1]['in_response_to_tweet_id'], result[0]['tweet_id'])
        self.assertEqual(result[0]['author_id'], result[1]['author_id'])
        self.assertNotEqual(result[0]['author_id'], '123')

    def test_duplicates_removed(self):
        self.assertEqual(len(clean_rows([row(), row()])), 1)

    def test_conflicting_duplicates_rejected(self):
        with self.assertRaises(ValueError):
            clean_rows([row(), row(text='different')])

    def test_invalid_response_rejected(self):
        with self.assertRaises(ValueError):
            parse_responses('100, invalid')

    def test_invalid_inbound_rejected(self):
        with self.assertRaises(ValueError):
            clean_rows([row(inbound='unknown')])


if __name__ == '__main__':
    unittest.main()
