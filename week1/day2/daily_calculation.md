# Daily token estimate

Assume 200 incoming messages per day, each like one shop sentence. Each language row assumes all 200 messages use that language. Responses and chat overhead are excluded.

| Model | Language | Mean input tokens | Daily input tokens |
|---|---|---:|---:|
| gpt-4 | English | 6.0 | 1200 |
| gpt-4 | Roman Urdu | 10.5 | 2100 |
| gpt-4 | Urdu | 26.9 | 5380 |
| gpt-4o | English | 6.0 | 1200 |
| gpt-4o | Roman Urdu | 9.5 | 1900 |
| gpt-4o | Urdu | 9.6 | 1920 |

Formula = (10 shop sentence tokens / 10) × 200. For mixed traffic, weight each language mean by its share. Multiply tokens by the applicable price per token to estimate input cost. Add output and request overhead separately.
