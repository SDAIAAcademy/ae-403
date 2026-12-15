# Changes

## 2027.3.0 (2026-12-14)

Aligned with the AI Engineering track so that no topic is taught twice: canary basics stay with AE-205 and canary statistics with AE-305, load tests and fleet sizing with AE-205, goodput measurement with AE-401, and client retries with AE-204.

- Replaced: day 3, session 3, "Canary and rollback" becomes "Error-budget policy for releases". Removed `canary-recap`, `old-gate`, `minimum-sample`, `canary-decisions` and `check-canary`; added `change-classes`, `freeze-thaw`, `quarter-log`, `exceptions`, `dependency-burn`, `big-incident-review` and `check-release`; `gate-as-policy` now shows the release gate that reads the remaining budget. Lab 3.3 is now "The release policy over a quarter" (`D3_3_release_policy.ipynb`): rolling remaining budget, freeze and thaw, burn caused by a dependency and a gate that logs a reason for every decision.
- Moved: `release-policy` and `five-requests` from day 1, session 3, to day 3, session 3. Day 1, session 3 keeps objectives and budget arithmetic and gains `budget-in-minutes`, `normal-burn` and `budget-spenders`; step 4 of lab 1.3 now measures the normal burn rate of each budget instead of deciding releases.
- Re-aimed: day 2, session 1, "Capacity with headroom" becomes "Headroom and failure domains". Removed `goodput-definition`, `goodput-curve`, `operating-point` and `check-curve`; `busiest-hour` is now a recall of AE-205's sizing; added `failure-domain`, `zone-loss-arithmetic`, `zone-loss-replay`, `n-minus-one`, `zones-cost`, `spread-replicas`, `hidden-domain` and `check-zone`; `queue-tail` and `capacity-standard` rewritten. Lab 2.1 is now "Capacity after losing a zone" (`D2_1_failure_domains.ipynb`).
- Re-aimed: day 2, session 4 no longer teaches retry budgets and backoff (AE-204's). `retry-storm` is a single recall slide; added `zone-loss-hypothesis`, `zone-loss-results` and `check-zone-chaos` (replaces `check-storm`); step 4 of lab 2.4 loses a zone of the new placement at the busiest hour, with and without the gateway of lab 2.2.
- Pace: day 4 gains `hash-explained`, `signing-terms`, `licence-gate` and `risk-arithmetic`, and spells out DSSE and BOM on first use.
- Changed: outcomes LO1, LO2 and LO3, the description, the tagline, the case summary and the titles of day 3 and labs 1.3, 2.1, 2.4 and 3.3. The prerequisite on reading a goodput curve (AE-401) becomes "Has sized a model-serving fleet from a load test of one replica (taught in AE-205)".
- Added: data `capacity_standard.json`, `dependencies.csv`, `quarter_budget.csv`, `quarter_requests.csv` and `quarter_incidents.csv`; `relia.zone_loss`, `relia.survivors` and `relia.busiest_hour_trace`. Removed: `relia.retry_storm`, the canary simulator and `labs/release/analysis-template.yaml`.
- Questions: 20 exam-style practice questions added (one per teaching session and four more). Removed `q-deg-retry` and `q-inc-canary`; `q-cap-order` now orders the steps of sizing for a lost zone; `q-cap-goodput` moves to session 2; `q-int-bom` has exactly two right options; ten wrong options in older questions were lengthened so the right answer is not the longest.
- Case: the invented organisation and service names are replaced by descriptions (a national postal and parcels operator, the case organisation; the parcel assistant; the delivery-estimate assistant), the cities by coded labels City C1 to City C10 and the street names by Street S-01 to S-05. Model artefacts are `assistant-small-v1`, `assistant-small-v1-mirror` and `assistant-tiny-q4`, re-signed with a new one-time release key; the readiness data is in `data/estimate/`. Data regenerated with seed 403 and reference results refreshed.

## 2027.2.0 (2026-11-24)

- Added: the success and time of a flow whose steps run one after the other, and how to choose the step to improve from the objective that is missed, `chain-of-steps`, `chain-arithmetic` and `chain-which-step` (day 1, session 4); the stretch of lab 1.4 computes the redelivery flow's completion as the product of its step pass rates, its time as the sum of its step times, and names the step to improve.
- Added: one practice question, `q-slo-chain-step`.
- Added: `labs/_tools/chain_reliability.py`, which computes every number on the new slides and in the new question.
- Tightened: `escalation-signal` (day 1) loses one line, moved to its notes, to keep the session at its length.
