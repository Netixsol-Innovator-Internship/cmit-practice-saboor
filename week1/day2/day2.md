# Day 2 · Multilingual token experiment

## Objective and method

I compared English, Roman Urdu and Urdu script to see how text becomes tokens and how a language model predicts what comes next. My hypothesis was that Urdu script would need the most tokens because some Urdu characters and word pieces may be less common in a tokenizer’s vocabulary.

I counted 10 practice sentence triples and 10 triples for an online stationery shop. The assignment did not provide the ten sample sentences, so I wrote the practice examples. Each triple conveys approximately the same meaning. I used the GPT-4 and GPT-4o text encodings in tiktoken and counted punctuation, spaces and digits as part of the text.

## Findings

| Set and encoding | English | Roman Urdu | Urdu |
|---|---:|---:|---:|
| Practice · GPT-4 | 49 | 83 | 192 |
| Practice · GPT-4o | 49 | 76 | 73 |
| Shop · GPT-4 | 60 | 105 | 269 |
| Shop · GPT-4o | 60 | 95 | 96 |

The hypothesis held for both GPT-4 sets and for the GPT-4o shop set. Roman Urdu was slightly higher in the GPT-4o practice set. Token counts depend on vocabulary and spelling. For example, “acha” used one token in both encodings, while “achha” used two.

## Prediction and practical impact

DistilGPT2 ranked five single-token word candidates for each of three English prompts. For “Your order will arrive”, the highest-ranked candidate was “in” with a next-token probability of about 0.214. The model predicts tokens from the preceding context. Attention helps it weigh relationships among earlier tokens. A word can span several tokens, so the reported probabilities describe individual tokens.

For 200 daily messages matching the shop examples, estimated GPT-4 input usage is 1,200 tokens in English, 2,100 in Roman Urdu or 5,380 in Urdu. GPT-4o estimates are 1,200, 1,900 and 1,920 respectively. These estimates exclude replies and chat formatting. Cost depends on input and output rates. More tokens can increase processing time and use more of the model’s limited context window. DistilGPT2 has a 1,024-token context window shared by the prompt and continuation. I did not measure latency or API costs.
