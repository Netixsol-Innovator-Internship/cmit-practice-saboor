"""Reproduce the day 2 experiment. Run with --predict to also load DistilGPT2."""
import argparse
import csv
import json
from pathlib import Path

import tiktoken

ROOT = Path(__file__).resolve().parent
OUT = ROOT / "results"
ENCODINGS = {"gpt-4": "cl100k_base", "gpt-4o": "o200k_base"}

# The assignment did not include its ten sample sentences. These are practice examples.
PRACTICE = [
    ("Good morning.", "Subah bakhair.", "صبح بخیر۔"),
    ("How are you?", "Aap kaise hain?", "آپ کیسے ہیں؟"),
    ("I am learning English.", "Main English seekh raha hoon.", "میں انگریزی سیکھ رہا ہوں۔"),
    ("Please open the door.", "Meherbani karke darwaza kholen.", "مہربانی کر کے دروازہ کھولیں۔"),
    ("The weather is cold today.", "Aaj mausam thanda hai.", "آج موسم ٹھنڈا ہے۔"),
    ("Where is the book?", "Kitab kahan hai?", "کتاب کہاں ہے؟"),
    ("Thank you for your help.", "Aap ki madad ka shukriya.", "آپ کی مدد کا شکریہ۔"),
    ("We will meet tomorrow.", "Hum kal milenge.", "ہم کل ملیں گے۔"),
    ("The train is late.", "Train dair se hai.", "ٹرین دیر سے ہے۔"),
    ("Please drink some water.", "Meherbani karke pani piyen.", "مہربانی کر کے پانی پیئیں۔"),
]
# Business chosen for this exercise: a small online stationery shop.
SHOP = [
    ("Your order is ready.", "Aap ka order tayyar hai.", "آپ کا آرڈر تیار ہے۔"),
    ("The notebook costs 250 rupees.", "Notebook ki qeemat 250 rupay hai.", "نوٹ بک کی قیمت 250 روپے ہے۔"),
    ("We deliver in two days.", "Hum do din mein delivery karte hain.", "ہم دو دن میں ڈیلیوری کرتے ہیں۔"),
    ("Please share your address.", "Apna pata bhej dein.", "اپنا پتہ بھیج دیں۔"),
    ("This pen is available in blue.", "Yeh pen neelay rang mein dastiyab hai.", "یہ قلم نیلے رنگ میں دستیاب ہے۔"),
    ("Your payment is confirmed.", "Aap ki payment confirm ho gayi hai.", "آپ کی ادائیگی کی تصدیق ہو گئی ہے۔"),
    ("The red folder is sold out.", "Laal folder khatam ho gaya hai.", "سرخ فولڈر ختم ہو گیا ہے۔"),
    ("Would you like a discount?", "Kya aap discount chahte hain?", "کیا آپ رعایت چاہتے ہیں؟"),
    ("We accept cash on delivery.", "Hum cash on delivery qabool karte hain.", "ہم کیش آن ڈیلیوری قبول کرتے ہیں۔"),
    ("Please check your parcel.", "Apna parcel check kar lein.", "اپنا پارسل چیک کر لیں۔"),
]
SPELLINGS = [
    ("thank you", ["shukriya", "shukria", "shukriyah"]),
    ("water", ["pani", "paani", "panee"]),
    ("how", ["kaise", "kaisay", "kayse"]),
    ("good", ["acha", "achha", "achaa"]),
]
PROMPTS = ["The price of this item is", "Please send your order to", "Your order will arrive"]


def write_csv(name, rows):
    with (OUT / name).open("w", encoding="utf-8-sig", newline="") as f:
        writer = csv.DictWriter(f, fieldnames=list(rows[0]))
        writer.writeheader()
        writer.writerows(rows)


def counts():
    enc = {model: tiktoken.get_encoding(name) for model, name in ENCODINGS.items()}
    def count(text, model):
        return len(enc[model].encode(text, disallowed_special=()))
    rows = []
    for group, sentences in [("practice", PRACTICE), ("shop", SHOP)]:
        for number, sentence in enumerate(sentences, 1):
            for language, text in zip(["English", "Roman Urdu", "Urdu"], sentence):
                rows.append({"group": group, "sentence_id": number, "language": language,
                             "text": text, **{m: count(text, m) for m in enc}})
    write_csv("my_token_counts.csv", rows)
    # Root copy is the requested deliverable.
    (ROOT / "my_token_counts.csv").write_bytes((OUT / "my_token_counts.csv").read_bytes())
    spelling_rows = []
    for meaning, variants in SPELLINGS:
        for variant in variants:
            spelling_rows.append({"meaning": meaning, "spelling": variant,
                                  **{m: count(variant, m) for m in enc}})
    write_csv("spelling_comparison.csv", spelling_rows)
    lines = ["# Spelling comparison", "", "Roman Urdu variants, counted in isolation.", "",
             "| Meaning | Spelling | GPT-4 | GPT-4o |", "|---|---|---:|---:|"]
    for row in spelling_rows:
        lines.append(f"| {row['meaning']} | {row['spelling']} | {row['gpt-4']} | {row['gpt-4o']} |")
    (ROOT / "spelling_comparison.md").write_text("\n".join(lines) + "\n", encoding="utf-8")
    summary = {}
    for group in ["practice", "shop"]:
        summary[group] = {}
        for model in enc:
            summary[group][model] = {
                lang: sum(r[model] for r in rows if r["group"] == group and r["language"] == lang)
                for lang in ["English", "Roman Urdu", "Urdu"]
            }
    (OUT / "summary.json").write_text(json.dumps(summary, indent=2), encoding="utf-8")
    daily = []
    for model, totals in summary["shop"].items():
        for lang, total in totals.items():
            daily.append({"model": model, "language": lang, "shop_sentences": 10,
                          "total_sample_tokens": total, "mean_input_tokens": total / 10,
                          "messages_per_day": 200, "estimated_input_tokens_per_day": total * 20})
    write_csv("daily_tokens.csv", daily)
    daily_lines = ["# Daily token estimate", "",
                   "Assume 200 incoming messages per day, each like one shop sentence. Each language row assumes all 200 messages use that language. Responses and chat overhead are excluded.", "",
                   "| Model | Language | Mean input tokens | Daily input tokens |", "|---|---|---:|---:|"]
    for r in daily:
        daily_lines.append(f"| {r['model']} | {r['language']} | {r['mean_input_tokens']:.1f} | {r['estimated_input_tokens_per_day']} |")
    daily_lines += ["", "Formula = (10 shop sentence tokens / 10) × 200. For mixed traffic, weight each language mean by its share. Multiply tokens by the applicable price per token to estimate input cost. Add output and request overhead separately."]
    (ROOT / "daily_calculation.md").write_text("\n".join(daily_lines) + "\n", encoding="utf-8")
    return summary


def predict():
    import torch
    from transformers import AutoModelForCausalLM, AutoTokenizer
    model_id = "distilbert/distilgpt2"
    revision = "2290a62682d06624634c1f46a6ad5be0f47f38aa"
    tokenizer = AutoTokenizer.from_pretrained(model_id, revision=revision, cache_dir=str(ROOT / ".cache" / "hf"))
    model = AutoModelForCausalLM.from_pretrained(model_id, revision=revision, cache_dir=str(ROOT / ".cache" / "hf"))
    model.eval()
    rows = []
    for prompt in PROMPTS:
        inputs = tokenizer(prompt, return_tensors="pt")
        with torch.inference_mode():
            logits = model(**inputs).logits[0, -1]
            probabilities = torch.softmax(logits, dim=-1)
        # Rank only tokens that decode to a leading space followed by letters.
        # These are single-token word candidates, not full word probabilities.
        rank = 0
        for token_id in torch.argsort(probabilities, descending=True).tolist():
            token = tokenizer.decode([token_id], clean_up_tokenization_spaces=False)
            if token.startswith(" ") and token[1:].isalpha():
                rank += 1
                rows.append({"model": model_id, "prompt": prompt, "rank": rank,
                             "candidate": token.strip(), "token_id": token_id,
                             "next_token_probability": round(probabilities[token_id].item(), 8)})
                if rank == 5:
                    break
    write_csv("next_word_predictions.csv", rows)
    lines = ["# Next-word prediction results", "",
             "Model: DistilGPT2. Candidates are the five highest-probability next tokens that start with a space and contain only letters after it. Probabilities are unconditional next-token probabilities. A token can be a word prefix, so these are single-token word candidates, not whole-word probabilities.", ""]
    for prompt in PROMPTS:
        lines += [f"## {prompt}", "", "| Rank | Candidate | Probability |", "|---:|---|---:|"]
        for r in rows:
            if r["prompt"] == prompt:
                lines.append(f"| {r['rank']} | {r['candidate']} | {r['next_token_probability']:.6f} |")
        lines.append("")
    (ROOT / "next_word_predictions.md").write_text("\n".join(lines), encoding="utf-8")


if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("--predict", action="store_true")
    args = parser.parse_args()
    OUT.mkdir(exist_ok=True)
    print(json.dumps(counts(), indent=2))
    if args.predict:
        predict()
