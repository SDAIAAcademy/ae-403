# Changes

## 2027.6.2 (2026-12-24)

No outcome, slide id, lab, data or question changed.

- Capstone: the last slide names the AI Engineering badge's Expert level, and the notes no longer use the badge's level for the defence.
- Notes: the deadline of the follow-up task is the one on the slide, and the note on the capacity standard (Day 2) no longer speaks of an expert.

## 2027.6.1 (2026-12-24)

No slide face, lab, data, outcome or question changed.

- The audience line now opens with "Practitioners", the word the Academy uses for people who do, or are training to do, the hands-on work of a field. It said "Specialists". Who the course is for has not changed. The notes of the first slide no longer call it "an expert course".

## 2027.6.0 (2026-12-22)

One change: the admission policy for the cluster uses the format that Kyverno enforces today. No lab result, checkpoint or answer key changed.

- `labs/release/kyverno-model-admission.yaml` is now a ValidatingPolicy (`policies.kyverno.io/v1`, action Deny). It holds the same three rules: a verified signature, a bill of materials, an allowed licence. The old file was a ClusterPolicy, which Kyverno 1.20 and later do not enforce.
- Day 4: the slide `cluster-admission` shows the new form. Its notes, and those of `gate-fails-closed`, warn that copied examples of the old kind protect nothing.
- Sources: the Kyverno link points to the ValidatingPolicy page.

## 2027.5.0 (2026-12-20)

The course promises only what it has. No slide id, checkpoint key, outcome, lab result or data file changed.

- The supervised entry and exit checks are no longer promised, because the course has no paper for them. Their 20% goes to the other two parts in proportion: the capstone rubric is now 75% of the result and the panel defence 25%. The points inside the rubric stay.
- Passing is 70% overall and at least 60% on the capstone rubric.
- The capstone day opens with the expectations and the final preparation; the time of the exit check goes to these and to the defences (`agenda`, and `next` on day 4).
- Trainer notes on days 1 and 3 and the text of Lab 3.2 no longer mention the checks. The Day 3 game day stays without AI, and the pre-work stays.

## 2027.4.1 (2026-12-20)

Corrections after a check of every figure against the labs' full run. No answer key, outcome, data file, reference result or calculation changed, and every slide id is kept.

- Day 2, `route-by-language`: 87.1% and 91.1% cover all the questions of a language, tracking included, and the column now says so; help questions alone pass 85.0% in English and 89.0% in Arabic. The same in the answer of `review-day2` (day 3) and the answer key of lab 2.3. The notes of `fallback-fails-arabic` no longer blame tracking questions for the lower Arabic rate.
- Staff summaries have prompts about twice as long as the other classes, not three times (`cap-not-enough`, lab 2.2). Lab 2.2's first question: the gateway releases tracking first; tracking waits because other requests already hold the places.
- Day 1: the loops that end in 70% abandoned sessions make 8 to 12 offers, not 6 to 12 (`loops-cost`); the minimum duration, not the minimum sample, removes the one-minute incidents (`small-numbers`).
- Lab text: lab 1.2 gives the reason its check tests for the Arabic gap; lab 1.3 says 97.1% (2.9% of 5%), and that the two-day drop spent more than half of what was left; lab 2.3 says 80% overall and 87% in English.
- Kyverno 1.20 no longer enforces a ClusterPolicy: the notes of `cluster-admission` and `gate-fails-closed` and the header of `labs/release/kyverno-model-admission.yaml` name the versions and the ValidatingPolicy that replaces it.
- Questions: one wrong option and the explanation of `q-int-bom`, and the stem of `review-day3` (day 4), reworded so that only the key is right.

## 2027.4.0 (2026-12-20)

Pacing of the four teaching days. No question, answer key, outcome, measured number, data file or lab code changed, and every slide id is kept.

- Added: `course-map` (the generated course map) and `course-assumes` (a refresher of four ideas) at the start of day 1, and a `terms` list in `course.json`: 63 terms, each defined on the slide that first needs it.
- Changed: results, table cells and lists now appear step by step, after the trainer has asked for a prediction; the notes say what each press shows. Headings, kickers and coloured rows that gave the answer away are reworded.
- Changed: ideas from other courses (replica, goodput, canary, rollback, paging alert, personal data breach) are recapped in one line where they are needed; pointers to other courses are in the notes only.
- Review fixes: questions that the screen, the agenda or the slide before had already answered are reworded or told. `shed-counts` (day 2) counts the shed staff summaries as well as the help questions: 14% of the month's budget for P2, 23% with P3. `quality-is-sampled` (day 1) gives a direct test of the gap as its reason; the bars of `exclusions-move-numbers` follow one scale.
- Corrected: the spike of day 2's surge is about 1.5 times one replica's goodput, not 1.7 (3.15 requests a second against 2.13); after the update on day 3 about 40% of Arabic answers fail (39.8% in the replayed day), where the slides gave the generator's setting of 38%. The same two figures in the text of labs 2.2 and 3.1.
- Wording: the text of labs 1.1, 2.1 and 3.3 (no code), the capstone notes and the closing slide; the README follows `course.json` again (outcomes LO1 to LO3, case summary, prerequisites, supervised checks).

## 2027.3.1 (2026-12-15)

- Questions: two exam-style practice questions on the slides added in 2027.3.0: `q-inc-review-trigger` (day 3, session 4: which review trigger an incident record meets, from `review-triggers`) and `q-int-key-leak` (day 4, session 2: revoke a leaked key, then re-sign only the models whose files match their recorded hashes, from `key-rotation`). No slide changed.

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
- Review fixes (2026-12-15), neighbours: `good-over-valid` is a recall of AE-205's indicator, and the outcome of day 1, session 2 now names the three indicators it defines; `chain-arithmetic` recalls AE-302's compounding success; grader calibration is cited to AE-303; `admission-first` leaves cluster priority and preemption to AE-307 and engine admission to AE-401; `retry-storm` names AE-203 (one model call) and AE-204 (between services), and `timeout-length` recalls AE-204's timeouts; `breach-procedure` is a recall of FN-106 and cites Article 24 of the Implementing Regulation; `case-to-test` cites AE-305's trace replay by topic.
- Review fixes (2026-12-15), pace: every day now has at least 1,900 words of explanation outside tables and code, at most 2,600 in all. Day 2 adds `queue-bound` (a queue deeper than the objective allows), `shed-counts` (a shed request is a bad event), `mode-entry-exit` (entering and leaving a degraded mode) and `degraded-budget` (a mode at the 85% floor against an outage); day 3 adds `declare-early`, `mitigation-options`, `status-updates`, `lead-hand-over`, `incident-over`, `review-triggers`, `impact-in-numbers` and `actions-to-closure`; day 4 adds `pin-revision`, `verify-at-load`, `key-custody`, `key-rotation`, `bom-with-release` and `gate-fails-closed`. Wording on other day 2 slides is shorter to stay inside the length; `shed-early`'s 1 s deadline moves to `queue-bound`.
- Review fixes (2026-12-15), accuracy: `n-minus-one` says its four-zone line holds for equal zones and gives the general test in the notes (2 + 2 + 1 + 1 also survives a loss); `freeze-thaw` and Lab 3.3 say the freeze ends on day 105, when day 74 leaves the 30-day window, not when all three bad days have left (notebooks regenerated and rerun); `spread-replicas` notes give Kubernetes' known limitation on pod removal as the reason for the daily count; `check-flow` uses a role without a pronoun.

## 2027.2.0 (2026-11-24)

- Added: the success and time of a flow whose steps run one after the other, and how to choose the step to improve from the objective that is missed, `chain-of-steps`, `chain-arithmetic` and `chain-which-step` (day 1, session 4); the stretch of lab 1.4 computes the redelivery flow's completion as the product of its step pass rates, its time as the sum of its step times, and names the step to improve.
- Added: one practice question, `q-slo-chain-step`.
- Added: `labs/_tools/chain_reliability.py`, which computes every number on the new slides and in the new question.
- Tightened: `escalation-signal` (day 1) loses one line, moved to its notes, to keep the session at its length.
