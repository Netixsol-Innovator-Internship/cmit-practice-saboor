# Day 5 Presentation Notes

## Business problem

The business is a travel agency. Customers ask about finding travel deals, bookings, busy seasons, personalized trips, cancellations, hotel overbooking, repeat bookings, visa information and complaints. The agency needs answers that are useful and clear in English, Roman Urdu and Urdu. I ran the same 20 questions on Qwen3.5-2B and Qwen3.5-4B with the same prompt and 150-token answer limit.

## Comparison table

| Model | Quality total / 40 | English avg / 2 | Roman Urdu avg / 2 | Urdu avg / 2 | Avg time (s) | Tokens/s | Peak GPU (GiB) |
|---|---:|---:|---:|---:|---:|---:|---:|
| Qwen3.5-2B | 31 | 2.00 | 1.67 | 0.83 | 3.758 | 22.039 | 4.173 |
| Qwen3.5-4B | 37 | 2.00 | 2.00 | 1.50 | 5.560 | 16.119 | 8.570 |

## Two failures

1. **Qwen3.5-2B, Question 18 (visa information):** The question was “ٹریول ایجنسی بیرون ملک سفر کے لیے ویزا کی معلومات کیسے درست رکھ سکتی ہے؟” The answer talks about reviewing visa policies, then suggests submitting a file for the agency to “test.” It does not explain a reliable process for keeping visa rules current. That could give a traveler confusing or outdated guidance and cause travel disruption or lost fees.
2. **Qwen3.5-2B, Question 20 (complaints):** The answer was “ٹریول ایجنسی اپنی خدمات کی تصدیق کے لیے گاہکوں سے یہ سوالات پوچھتی ہے کہ وہ کس ٹریلنگ سروس کا استعمال کر رہے ہیں، کیا وہ اپنی ٹریلنگ سروس کے لیے کوئی خاص ڈیٹا یا معلومات فراہم کر رہے ہیں، اور کیا وہ اس ایجنسی کے ساتھ کوئی مسئلہ یا شکایت کا سامنا کر رہے ہیں۔” It does not explain complaint resolution; the customer may feel ignored and the agency could lose trust or repeat business.

## Good answer from the notebook

**Qwen3.5-4B, Question 1:** “How can a travel agency attract more customers through social media?”

**Answer:** “Travel agencies can attract more customers by creating engaging visual content like high-quality photos and short videos that showcase stunning destinations. They should actively use targeted social media ads to reach specific travel interests and encourage user-generated content through contests or travel tips. Consistently interacting with followers by responding to comments and messages builds trust and encourages potential clients to book trips.”

This answer gives practical social media actions: destination stories, targeted ads, customer content and follower offers.

## Bad answer from the notebook

**Qwen3.5-2B, Question 20:** “ٹریول ایجنسی اپنی خدمات کے معیار کو جانچنے کے لیے گاہکوں سے کیا سوالات پوچھے؟”

**Answer:** “ٹریول ایجنسی اپنی خدمات کی تصدیق کے لیے گاہکوں سے یہ سوالات پوچھتی ہے کہ وہ کس ٹریلنگ سروس کا استعمال کر رہے ہیں، کیا وہ اپنی ٹریلنگ سروس کے لیے کوئی خاص ڈیٹا یا معلومات فراہم کر رہے ہیں، اور کیا وہ اس ایجنسی کے ساتھ کوئی مسئلہ یا شکایت کا سامنا کر رہے ہیں۔”

This is unrelated to resolving complaints, so it is a clear example of an answer that should not be sent to a customer without review.

## Decision

I choose **Qwen3.5-4B** for travel-agency draft answers. It scored **37/40**, six points higher than 2B, and had stronger Roman Urdu and Urdu averages. Its weakness is speed: it took **5.560 seconds** on average compared with **3.758 seconds** for 2B. I would still choose 4B for better answer quality, while having staff verify visa, cancellation and complaint advice before sending it.
