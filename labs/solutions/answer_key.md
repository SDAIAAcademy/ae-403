# Answer key: expected results of the labs

The figures come from the solution notebooks in their full run (not `RELIA_QUICK=1`), on the data
written by `prepare_data.py` with seed 403. The full reference results are in `data/reference/`.
Answers written by participants differ in wording; the numbers and decisions should match.

## Day 1 · Objectives that match what users need

| Lab | Expected result |
|---|---|
| 1.1 What the uptime check missed | Five incidents in the week; the uptime probe saw one of them and missed four (empty answers, wrong answers, slow first tokens and an Arabic-only failure all returned HTTP 200). |
| 1.2 Four indicators from one day | Availability counted honestly (good over valid events, with exclusions stated) is 98.95%; the naive count is lower (96.58%) because it counts invalid requests, and adding the probe barely changes it (99.06%). Latency is time to first token and time per output token at the 95th percentile; quality is the graded pass rate per language with its sample size. |
| 1.3 Objectives and their budgets | The Arabic quality budget is the most spent (about 81% burned, 19% left); week 3 burned the most first-token and Arabic quality budget (slow evenings on days 17 and 18, the Arabic drop from day 20). Normal burn rates on the median day: availability 0.13, first token 0.30, English quality 0.42, Arabic quality 0.58, so ordinary days alone spend 58% of the Arabic budget. Stretch: 0.5% of 43,200 minutes is 216 minutes of full outage at even traffic. |
| 1.4 Indicators for the redelivery flow | Per call 98.9% success, per task 79.5%: an objective per call overstates what users get. The task objective and its cost per completed task go into the objectives document. Stretch: the step pass rates are 100%, 92.25%, 89.11% and 96.65%, and their product is the completion, 79.45%; `offer_slots` gains most if fixed (9.7 points), ahead of `check_eligibility` (6.7 points, mostly correct escalations); one call per step takes 4.3 s. |

## Day 2 · Capacity and failure

| Lab | Expected result |
|---|---|
| 2.1 Capacity after losing a zone | Busiest hour 7.64 requests a second (day 27, 20:00); 5 replicas at 2.13 good requests a second each, placed 3 in zone-a and 2 in zone-b. Losing zone-a leaves 2 replicas at 3.82 a second each and 2.0% of tracking within 1.5 s; losing zone-b leaves 3 at 2.55 and 7.6%. Sized for the loss of one zone: 2 zones need 8 replicas, 3 zones 6 (2 per zone), 4 zones 8; the cheapest is 2 + 2 + 2 at SAR 194,400 a month, against SAR 162,000 today. After losing a zone of the new placement, 4 replicas at 1.91 a second keep 94.4% of tracking within 1.5 s without admission control. Single-zone parts: the retrieval index (zone-a), the tracking database primary (zone-b) and the quality grading queue (zone-c). |
| 2.2 A cap and priority shedding | With a cap alone, P1 tracking misses its objective in the spike. With priority shedding, P1 is never shed and meets its objective (96.3%); P2 sheds 29%, P3 67% and resumes after the spike. |
| 2.3 Fallback model and cached answers | The smaller fallback model keeps answering but its Arabic quality falls to about 73%. The cache is cleaned first: 9 tracking answers with personal data and 7 stale answers are removed. Routing Arabic help questions to the cleaned cache first gives 91.1% of all Arabic questions with the engine down, tracking included (89.0% of the help questions alone); every degraded answer is disclosed. |
| 2.4 Outage, timeout and a lost zone | The experiment states a hypothesis, a minimum service, a blast radius and abort conditions. Retrieval outage and provider timeout keep the minimum service with the degraded modes. Without the cache, the retrieval outage gives 2,377 silent failures; with it, none, and 64.8% of help questions are answered. Only the 3-second timeout keeps the p95 within 5 s (3.9 s). Losing zone-a at the busiest hour: today's placement with the gateway keeps 81.1% of tracking within 1.5 s (fails); 2 + 2 + 2 without the gateway 94.4% (fails); 2 + 2 + 2 with the gateway 98.2%, with 6.7% of help questions shed. |

## Day 3 · Incidents and release policy

| Lab | Expected result |
|---|---|
| 3.1 A burn-rate alert on quality | On the replay day the model update at slot 130 breaks Arabic answers. The quality tier (1 h and 5 min windows at burn rate 6) fires first, about 35 minutes after the regression starts; the slow-page tier fires hours later; the fast-page tier and any alert on all traffic combined never fire. |
| 3.2 Game day: a model-update regression | Roles assigned at 2 minutes, incident declared at 1, mitigation (rollback) at 5 minutes. The decision log has 10 entries, each with a reason. Rolling back first exposes 32 answers carrying another customer's data, against 56 when the team diagnoses first (35 minutes); the data protection officer is paged, the breach assessed, and SDAIA notified well inside 72 hours of awareness. |
| 3.3 The release policy over a quarter | Day 1's five requests: RR-1 and RR-5 freeze, the others go (RR-4 exempt). Over the quarter, Arabic quality is frozen from day 76 to day 104 and thaws on day 105 (26% left); availability is frozen from day 62 to day 91 after the database failover of day 61. On day 63 availability has 20% left as counted and 84% for the parcel assistant's own changes, so R-03 goes. The gate's log: R-01, R-02, R-03, R-04 (security), R-07 (reliability fix), R-08 and R-10 go; R-05 and R-11 go behind a canary; R-06 and R-09 freeze. INC-0802 (64% of the availability budget) and INC-0815 (30% of Arabic quality) need a review with a first-priority action; INC-0838 (17%) does not. |
| 3.4 Blameless review and regression test | The twelve failing cases become a regression test: v2.4 passes 0 of 12, v2.4.1 passes 12 of 12. Corrective actions each have an owner and a date; none names a person as the cause. |

## Day 4 · Integrity and readiness

| Lab | Expected result |
|---|---|
| 4.1 Provenance and the tampered file | Only `assistant-small-v1-mirror` differs from the publisher's list, in one file: `model-00002-of-00002.safetensors`. The finding says the bytes differ, not who changed them; decision: do not admit. `assistant-tiny-q4` matches but is licensed for research use only. |
| 4.2 Sign and verify a model folder | The signature verifies; after one character of `tokenizer.json` changes, verification fails naming that file; with the wrong public key, verification fails. The private key stays in `artifacts/`, which git ignores. |
| 4.3 Bill of materials and admission gate | The ML-BOM validates against CycloneDX 1.7. The gate admits `assistant-small-v1`, rejects the mirror on its signature (and its bill of materials hashes), and rejects `assistant-tiny-q4` on its licence alone. |
| 4.4 Readiness review of the delivery-estimate assistant | O1 (latency) is corrected from "met" to "partial": 2 s against the postal operator's 1.5 s standard. The top three findings are C1 (risk 16), S1 (15) and O2 (10). Decision: do not launch; S1, the unsigned fallback model, blocks until fixed; C1 and O2 are conditions within 14 days, each with its proof. |
