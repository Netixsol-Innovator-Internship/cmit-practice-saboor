# Day 4 Capstone Notes — Travel Agency Enquiry Assistant

**Prepared for:** Saboor Ali, Developer  
**Evidence reviewed:** Day 4 notebook, the Section 5 manual review CSV, the Section 6 failure CSV, sent-email log, and interview notes in the Day 4 folder.

## 1. Problem to explore

Small travel agencies may spend time replying to repeated questions and preparing travel quotes. Delayed replies can make it harder for customers to compare options and may leave staff less time for customers who are ready to book.

The interview notes describe a possible example: staff manually check fares and hotels for quote requests, while customers also ask about package prices, visa status and required documents. Those notes explicitly say the interview was imaginary and AI-generated. They are a practice scenario, not evidence from a real business interview.

## 2. Proposed capstone idea

Explore a travel-agency enquiry assistant that collects the basic details needed for a quote and answers routine questions using information approved by the agency.

The assistant could ask for:

- Destination and travel dates
- Number of travellers
- Approximate budget
- Relevant preferences, such as family travel or hotel needs

It could organize the request for an employee and share approved, current information about the agency's process. An employee should confirm live prices, availability, visa requirements, refunds and final booking details.

## 3. Why this idea is worth testing

In the practice interview scenario, the owner described repeated package-price questions, manual quote preparation, and unanswered messages after closing. These points suggest an enquiry-triage tool could be useful, but they need confirmation in a real interview before treating them as customer findings.

## 4. Model comparison

The notebook ran 20 travel-agency questions on each model, for 40 answers total. Both used FP16, greedy decoding and the same 150-token generation limit on a Tesla T4 GPU.

| Recorded result | Qwen3.5-2B | Qwen3.5-4B |
|---|---:|---:|
| Answers | 20 | 20 |
| Mean generation time | 6.748 seconds | 9.149 seconds |
| Mean generation speed | 22.233 tokens/second | 16.396 tokens/second |
| Peak allocated GPU memory | 4.160 GiB | 8.533 GiB |
| Sum of recorded scores | 32/40 | 32/40 |
| Mean recorded score | 1.6/2 | 1.6/2 |

In this run, the 2B model generated answers faster and used less GPU memory. The saved score totals are tied. The CSV's reasons repeat the scoring-guide descriptions rather than giving specific one-line explanations in the student's own words. Re-read the answers and verify the scores and reasons before presenting this as a fair manual evaluation.

## 5. Failure review

The Section 6 file lists these five candidate failures:

| Model | Question | Topic | Current note |
|---|---:|---|---|
| Qwen3.5-2B | 5 | Monthly profit | “Non relevant” |
| Qwen3.5-2B | 18 | Keeping visa information accurate | “Non relevant” |
| Qwen3.5-2B | 19 | Helping after a flight cancellation | “Non relevant” |
| Qwen3.5-4B | 10 | Handling customer complaints | “Non relevant” |
| Qwen3.5-4B | 18 | Keeping visa information accurate | “Non relevant” |

These entries identify the selected answers, but the current notes do not explain what each answer got wrong or give evidence for a cause. Review each full answer, then replace the generic note with a specific observation. For example, note whether an answer omitted a concrete next step, gave unsupported visa guidance, or failed to address the exact question. Do not assign a cause unless the answer supports it.

## 6. Interview and outreach status

Three introduction emails were sent to Travel Walji's, Matchless Tours & Travels, and AEG Corporate Travel. The sent-email log records the subjects and status.

The available interview-notes file is explicitly marked imaginary. A real interview with one business owner or manager remains to be completed. Ask permission, record their actual responses, and update this section with the business type, date, key workflow, pain points, and corrections to the proposed idea.

## 7. Risks and safeguards

- Prices and availability change. Show a timestamped source or ask a staff member to confirm.
- Visa guidance can change and has serious consequences. Link to current official sources and send uncertain cases to a person.
- Refunds and cancellations depend on booking terms. Avoid promising a refund or outcome without checking the booking.
- Protect customer information. Do not ask the assistant to collect passport scans or unnecessary personal details.
- Make it clear when a customer is speaking with an automated assistant and provide a way to reach staff.

## 8. How to evaluate a prototype

After a real interview confirms the workflow, test the assistant on approved sample enquiries. Measure:

- Time to collect complete quote details
- Time until a customer receives a first response
- Number of answers that require staff correction
- Whether the assistant hands off price, visa, refund and booking decisions appropriately
- Staff feedback on whether the collected information is useful

Do not claim improved bookings or saved staff hours until a pilot measures them.

## 9. Short presentation outline

1. **Problem:** Travel enquiries and quote preparation can take staff time.
2. **Evidence:** Summarize the real business interview once completed. The existing interview document is only a fictional practice exercise.
3. **Idea:** A travel enquiry assistant that gathers trip details and prepares a handoff.
4. **Model test:** 20 questions per model under matching settings; recorded speed and memory results.
5. **Quality and failures:** Present verified manual scores and specific evidence for five failures.
6. **Safeguards:** Human confirmation for live prices, availability, visas, refunds and bookings.
7. **Next step:** Interview one owner or manager, revise the idea, then test a small prototype on approved sample enquiries.

## 10. Items to finish before presenting

- Conduct and document one real owner or manager interview.
- Verify all 40 scores yourself and rewrite each reason in your own words.
- Explain the evidence and likely cause for each of the five selected failures.
- Update the proposal if the real interview points to a different problem.
