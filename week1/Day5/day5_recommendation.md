# Recommendation: Qwen3.5-4B for Travel Agency Questions

My business case is a travel agency that answers customer questions about social media marketing, bookings, peak-season challenges, personalized packages, cancellations, hotel overbooking, repeat customers, visa information and complaints. The notebook tested 20 questions in English, Roman Urdu and Urdu on both models, with the same prompt and 150-token limit.

I recommend **Qwen3.5-4B** for customer-facing draft answers, with a staff member checking travel, visa and disruption advice before it is sent. I chose it for three reasons: **(1)** its manual total was **37/40**, six points above 2B's **31/40**; **(2)** its language averages were **2.00/2 in English**, **2.00/2 in Roman Urdu**, and **1.50/2 in Urdu**, compared with 2B's **2.00/2**, **1.67/2**, and **0.83/2**; **(3)** 4B had no zero-score answers, while 2B had two. Together these results point to stronger answer quality from 4B, especially for Roman Urdu and Urdu customer questions. Its measured average response time was **5.560 seconds** versus **3.758 seconds** for 2B; its mean throughput was **16.119** versus **22.039 tokens/second**. I accept this speed tradeoff for the higher quality score.

## Five weak answers from the notebook

- **Qwen3.5-2B, Q6:** The answer suggests updating the booking and checking refund details, but gives no process for checking fees, alternatives or the actual booking policy. **Cause:** Partly answers cancellation handling, but leaves out agency-specific cancellation terms and clear next steps. **Possible business harm:** A customer could be given incomplete refund expectations or wait longer for a suitable option.
- **Qwen3.5-2B, Q18:** The answer mentions reviewing visa policies, then asks the customer to submit a file for the agency to test; it does not explain how the agency keeps visa rules current. **Cause:** Topic drift and an unclear, unsupported process. **Possible business harm:** Outdated or confusing visa guidance could cause denied boarding, lost fees or missed travel.
- **Qwen3.5-2B, Q20:** Instead of complaint-resolution steps, it asks confusing questions about a 'trailing service' and data. **Cause:** Non-relevant answer. **Possible business harm:** A complaint may remain unresolved, damaging customer trust and repeat bookings.
- **Qwen3.5-4B, Q9:** It says tourist forecasts can help marketing, investment and services, but does not explain how to turn a forecast into a practical staffing or package decision. **Cause:** Partially useful but lacks actionable detail (manual score: 1/2). **Possible business harm:** The agency may not know how to use the forecast for an operational decision.
- **Qwen3.5-4B, Q20:** The answer asks about program dates, fleet and extra services instead of explaining complaint handling. **Cause:** Non-relevant answer. **Possible business harm:** Complaints could escalate or lead to lost customers and reputational harm.

The notebook's failure log also labels Qwen3.5-4B Q19 “Non relevant,” but its saved answer does address flight-cancellation options. I did not count that as a confirmed failure; I used Q9 instead because its manual score is 1/2.

## Weakness and Next Test

One weakness of Qwen3.5-4B is its slower speed: its average answer time was 5.560 seconds, around 1.8 seconds more than Qwen3.5-2B. Next, I would test both models on more cancellation, visa and complaint scenarios, verify every claim against current official travel sources, and measure whether 4B's quality advantage is worth the extra response time for customers.
