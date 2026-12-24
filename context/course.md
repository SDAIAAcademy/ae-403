---
course: "Reliability Engineering for AI Services"
code: "AE-403"
version: "2027.6.2"
scope: "course"
language: "en"
view: "trainee"
source: "https://sdaiaacademy.github.io/ae-403/"
---

# Reliability Engineering for AI Services

Set, measure and defend the reliability standards of an AI service: objectives and error budgets, capacity that survives a lost zone, degraded modes, incidents, release policy and verified models

Participants set and defend reliability standards for AI services that other teams build. For a fictional postal and parcels operator running a bilingual tracking assistant on a self-hosted open-weight model with retrieval, they write service level objectives for availability, latency and answer quality, size and spread capacity so that the objectives survive the loss of a zone, set admission limits and shedding priorities, design and chaos-test degradation paths, lead incident drills and blameless reviews, decide releases from the remaining error budget, and admit models only after verifying signatures and bills of materials.

- **Audience:** Practitioners. Engineers who have completed the level 300 core or can show equivalent work: a production AI system they built, operated and can defend.
- **Prerequisites:** AE-305 Operating Machine Learning and Language Model Systems; AE-307 Container Orchestration and Cloud Infrastructure for AI Workloads; Has written alerting rules on service metrics; Runs containers on a single-node cluster; Has released a service through a canary or blue-green rollout; Has sized a model-serving fleet from a load test of one replica (taught in AE-205); Setup: a laptop CPU with uv, or Google Colab. Nothing downloads a model; the self-hosted engine is a calibrated simulator and the answers are recorded. Run 00_setup_check before Day 1; see labs/README.md.
- **Case study:** A national postal and parcels operator: The case organisation is a fictional national postal and parcels operator whose bilingual parcel assistant answers tracking, redelivery and help questions on a self-hosted open-weight model with retrieval over 3,000 Arabic and English help articles. Participants set its objectives, place its replicas across zones, decide its admission limit, design and chaos-test its degraded modes, run an incident drill on a silent quality regression, decide its releases from the remaining error budget, and admit models only after verifying signatures and bills of materials; all telemetry, traffic, answers, incidents and model artefacts are synthetic and generated with a fixed seed.

## Outcomes

- LO1 (Performance): Design service level objectives for availability, latency and answer quality, with error budgets and the policy that decides releases from them, given a month and a quarter of synthetic telemetry and a sampled online quality signal
- LO2 (Performance): Decide replicas per failure domain, an admission limit and shedding priorities that keep the objectives through the busiest hour and the loss of a zone, given a measured operating point, a recorded traffic trace, the service's dependencies and its objectives
- LO3 (Performance): Design degradation for overload and dependency failure using load shedding, a smaller fallback model and a cached-answer mode, given overload, retrieval outage, provider timeout and zone loss scenarios
- LO4 (Performance): Lead an incident drill from detection to recovery and write a blameless review, given a silent quality regression after a model update
- LO5 (Performance): Build a release gate that verifies model signatures, a bill of materials and licences before deployment, given signed, tampered and unlicensed model artefacts
- LO6 (Performance): Review another team's AI service for production readiness and set launch conditions, given a peer's service, its telemetry and a readiness checklist

## Day 1: Objectives that match what users need

Indicators and objectives for latency, availability and answer quality, sliced by language

#### [day1#title] Objectives that match what users need

*SDAIA Academy · Reliability Engineering for AI Services*

Day 1: Indicators and objectives for latency, availability and answer quality, sliced by language

AI Engineering Track · 4 teaching days + capstone day · 4 sessions · 4 labs · AE-403

#### [day1#agenda] Objectives that match what users need

*Today*

- **Session 1 · AI services fail differently**: An AI service can be up, fast on a probe and still wrong, slow or silent for its users
- **Session 2 · Indicators for latency and quality**: Indicators as good events over valid events: first-token time, per-token time, availability and a sampled quality grade
- **Session 3 · Objectives and error budgets**: Objectives tied to what users need, the budget they leave, and how much of it a normal month spends
- **Session 4 · Objectives for multi-step tasks**: A booking flow succeeds per task, not per call: completion, cost per completed task and escalation

#### [day1#course-map] The course at a glance

*Reliability Engineering for AI Services*

#### [day1#setup-check] One notebook proves the setup: run it before Session 1

*Before the first lab*

- **Colab:** open `00_setup_check.ipynb` from the course page and run all cells
- **Laptop:** `uv sync` in `labs/`, then the same notebook
- It imports every library, reads one data file per day and runs the simulator once
- No model is downloaded and no key is needed

- **What every lab starts from.** A supplied file in `labs/data/`. No lab needs the result of another lab: if you fall behind, the next lab still starts level.

### Session 1: AI services fail differently

#### [day1#s1] AI services fail differently

*Session 1*

- Name four ways an AI service fails while an uptime check stays green
- Read per-minute telemetry by language and by mode
- Separate what users felt from what the probe measured

Course map: Day 1 of 4, session 1 of 4

#### [day1#course-assumes] Four ideas this course uses from the first hour

*Before we start*

- A token is a piece of text the model reads or writes as one unit. Answers arrive token by token.
- The engine is the server that runs the model and works on many requests at once, in a batch.
- Retrieval searches an index of documents and puts the best passages into the prompt.
- The p95 is the time within which 95% of requests finish. The slowest 5% take longer.

#### [day1#meet-assistant] A national postal and parcels operator answers parcel questions with an assistant, in Arabic and English

*The case*

1. **Gateway** the front door: who comes in, and in what order
2. **Retrieval** 3,000 help articles, Arabic and English
3. **Self-hosted model** an open-weight model on the operator's own engine
4. **Tracking API** the parcel's status for a parcel number

- **Your role.** The reliability lead who sets the standards other teams must meet, and defends them.
- **Data.** All synthetic, fixed seed: telemetry, traffic, answers, incidents, model files.

#### [day1#up-but-wrong] An AI service can be up and still fail its users

*Four failure modes*

- **Wrong.** Fluent answers that are false, often in one language only.
- **Slow to start.** Long prompts wait in the queue; the first token takes seconds.
- **Slow to stream.** The answer arrives word by word, slower than reading speed.
- **Empty or cut.** Nothing useful arrives: the output limit cut the answer.

> **All four return HTTP 200, the code for success.** A status-code dashboard counts them as good.

#### [day1#probe-blind] How close is an uptime check to a real request?

*The uptime check*

An uptime check sends a probe: one small fixed request. Any answer counts as "up".

| The probe | A real parcel-assistant request |
| --- | --- |
| one tiny English prompt a minute | a question plus 1,000 to 3,000 tokens of retrieved articles |
| needs no retrieval | fails when the index is wrong or down |
| four output tokens | 60 to 300 tokens, streamed |
| never graded | right or wrong, in Arabic or English |

> **A probe measures the probe, not the users.**

#### [day1#week-telemetry] A week of telemetry, per minute and per language

*The telemetry*

```
# file: data/telemetry_week.csv
minute,day,lang,requests,errors,ttft_p95_ms,tpot_p95_ms,empty_answers,graded,passed
0,0,ar,22,0,914,41.1,0,1,1
0,0,en,11,0,783,33.4,0,0,0
```

- **ttft**: time to first token, the wait before the answer starts
- **tpot**: time per output token, the pace of the text after that
- **graded, passed**: the quality team checks about 5% of answers
- Minutes count from the start of the week, so every cohort reads the same data

#### [day1#what-users-felt] How much of the bad time did the probe see?

*One week, five incidents*

| Day | Minutes | Signal | Probe |
| --- | --- | --- | --- |
| 1 | 105 | Arabic quality below 85% | green |
| 2 | 70 | first token over 2 s at the evening peak | green |
| 3 | 50 | streaming over 120 ms a token | green |
| 4 | 40 | empty answers over 5% | green |
| 5 | 17 | server errors: the engine restarted | red |

One incident in five, and the shortest: 17 bad minutes of 282.

#### [day1#small-numbers] Eight answers graded, two failed: is that an incident?

*Night traffic*

- On paper, yes: a 75% pass rate. But one empty answer out of ten requests is also 10%
- Require a minimum sample (40 graded answers in 30 minutes) and a minimum duration (15 minutes)

- **The rule behind it.** A rate without a sample size is an opinion. Every quality number this week comes with its count.

#### [day1#check-probe] Which incident turns the probe red?

*Checkpoint*

**Question:** The parcel assistant's uptime check sends one short English prompt a minute. Which of these incidents does it detect?

- A. Arabic answers wrong after an index refresh
- B. First token over four seconds at the evening peak
- C. The engine pods restart and refuse every request
- D. Answers cut short at the output limit

#### [day1#lab-1-1] What the uptime check missed

Lab 1.1 · 25 min

Read a week of parcel-assistant telemetry and list the incidents an uptime check would miss, with their duration and the indicator that shows each one.

[Open in Colab](https://colab.research.google.com/github/SDAIAAcademy/ae-403/blob/main/labs/D1_1_uptime_blind_spots.ipynb)

- [ ] Load the week and plot requests, probe and errors (4 min)
- [ ] Find the minutes where the probe was green and users were not (7 min)
- [ ] Group them into incidents with a start, a duration and a signal (7 min)
- [ ] Name the indicator that would have caught each one (7 min)
- [ ] ✱ Stretch: Repeat the search for Arabic and English separately and compare

### Session 2: Indicators for latency and quality

#### [day1#s2] Indicators for latency and quality

*Session 2*

- Define availability, first-token and per-token indicators over valid events
- Exclude probes and client cancellations with a written reason
- Estimate a sampled quality rate with its interval, by language

Course map: Day 1 of 4, session 2 of 4

#### [day1#good-over-valid] A service level indicator (SLI) is good events divided by valid events

*From log to number*

1. **All events** every row in the log
2. **Valid** remove what the service owed nobody
3. **Good** met the threshold
4. **Indicator** good / valid

> **Write every exclusion down with its reason.** The exclusions are where an indicator is made to look better than the service, so a reviewer reads them first.

#### [day1#exclusions-move-numbers] The same day, counted three ways

*One day of requests*

Availability is the share of valid requests that were served.

| Item | Value |
| --- | --- |
| Cancels counted as failures | 96.58% |
| Probe and cancels excluded | 98.95% |
| Probe counted as a user | 99.06% |

In the log, a 499 is a user who closed the chat; a 429 is the parcel assistant refusing a user. Only the 429 is the service's fault.

#### [day1#two-latencies] First-token time and per-token time fail for different reasons

*Latency is two numbers*

- **Time to first token.** Waiting in the queue, plus reading the whole prompt. Grows with load and with prompt length. Users feel it as "is it working?"
- **Time per output token.** One step of the engine writes one token for every request in the batch. Grows with the batch size. Users feel it as text slower than they read.

The parcel assistant's thresholds: first token within **1,500 ms**, then within **100 ms** a token. On the lab day 94.2% and 98.9% of served requests met them.

#### [day1#quality-is-sampled] Is Arabic quality really lower, or is it the sample?

*Quality from a sample*

| Language | Graded | Pass rate | 95% interval |
| --- | --- | --- | --- |
| Arabic | 395 | 94.9% | 92.3% to 96.7% |
| English | 297 | 98.0% | 95.7% to 99.1% |

Graders follow a written rubric; the sample is random, not the answers someone complained about.

The 95% interval is the range in which the true rate plausibly lies, given the sample size.

> **Very likely lower.** The gap is 3 points; with samples this size, chance alone rarely makes one above 2.7. Report a sampled number with its interval.

#### [day1#slice-by-language] Every quality number is read one language at a time

*Responsible use*

- A slice is the same number for one group of users
- The parcel assistant's traffic is 60% Arabic: an average lets English mask an Arabic failure
- A change often fails one language more than the other
- The slice is part of the indicator, not a dashboard filter

- **The question for any review.** "Show me this number for Arabic users only." If the team cannot, the indicator is not defined yet.

#### [day1#indicator-spec] An indicator specification fits on five lines

*Write it down*

```
# file: Parcel-assistant indicators
availability: good = status 200; valid = users (not probe), not 499
first_token:  good = ttft_ms <= 1500 among served user requests
per_token:    good = tpot_ms <= 100 among served user requests
quality_ar:   good = passed; valid = graded Arabic answers (random 6%)
quality_en:   good = passed; valid = graded English answers (random 6%)
```

#### [day1#check-cancel] Is this request a bad event?

*Checkpoint*

**Question:** A customer closes the chat after two seconds, before the parcel assistant's first token. The gateway logs a 499. How should the availability indicator count it?

- A. As a bad event
- B. As a good event
- C. As half a bad event
- D. Excluded from valid events, and counted in its own abandonment signal

#### [day1#lab-1-2] Four indicators from one day

Lab 1.2 · 25 min

Define first-token time, per-token time, availability and a sampled quality grade on a day of request logs, with the exclusions written down and quality sliced by language with an interval.

[Open in Colab](https://colab.research.google.com/github/SDAIAAcademy/ae-403/blob/main/labs/D1_2_indicators.ipynb)

- [ ] Read the request log and its fields (3 min)
- [ ] Write the valid-event filter and its exclusions (6 min)
- [ ] Latency indicators: first token and per token (6 min)
- [ ] Availability as good over valid requests (4 min)
- [ ] Quality grade by language, with a 95% interval (6 min)
- [ ] ✱ Stretch: How many graded samples per day would narrow the Arabic interval to two points?

### Session 3: Objectives and error budgets

#### [day1#s3] Objectives and error budgets

*Session 3*

- Set an objective from a user task, not from last month
- Compute budget burn over a month and per week
- Find the objective whose budget a normal month already spends

Course map: Day 1 of 4, session 3 of 4

#### [day1#objective-from-task] A service level objective (SLO) is the level an indicator must keep

*A level to keep*

- **Set it from the task.** A customer waiting at the door needs the parcel status before the courier leaves: a first token within 1.5 s, an answer that is right.
- **Not from last month.** "We had 99.82%, so the objective is 99.8%." That describes the service, not what users need, and one bad day breaks it.

> **The parcel assistant's four:** availability 99.5%; first token within 1,500 ms for 95%; quality 95% for Arabic and 95% for English; all over a rolling 30 days, that is, the last 30 days on any day.

#### [day1#budget-arithmetic] The error budget is the bad events the objective allows

*What may fail*

- **0.5%** of valid requests may fail at 99.5%
- **0.18%** failed in the month (99.82%)
- **36%** of the availability budget burned

Burned = bad events / (1 - target) / valid events. It is a count of users, not of minutes.

#### [day1#budget-in-minutes] How long a full outage does the budget allow?

*The budget as time*

- **43,200** minutes in 30 days
- **0.5%** may fail at 99.5%
- **216** minutes of full outage, if traffic is even

Only a guide: traffic is not even. One hour down at the busiest evening, with twice the average traffic, spends the budget of two average hours.

#### [day1#month-budgets] Which budget has the least left?

*Four budgets, one month*

| Item | Value |
| --- | --- |
| Availability | 36% |
| First token | 46% |
| Quality, English | 43% |
| Quality, Arabic | 81% |

Share of each budget burned in the 30 days.

A 48-hour drop to 80% spent part of the Arabic budget. What spent the rest?

#### [day1#normal-burn] How fast does an ordinary day spend the budget?

*Days without an incident*

Burn rate = bad share / budget share (1 - target). At 1.0, a month spends the whole budget. A typical day gives the **normal** burn rate.

| Objective | Typical day, bad | Budget share | Normal burn |
| --- | --- | --- | --- |
| Availability, 99.5% | 0.06% | 0.5% | 0.13 |
| First token, 95% | 1.52% | 5% | 0.30 |
| Quality, English, 95% | 2.11% | 5% | 0.42 |
| Quality, Arabic, 95% | 2.92% | 5% | 0.58 |

#### [day1#tight-objective] An objective just below normal leaves no room to work

*Normal and objective*

- Arabic passes about 97.1% on a typical day; the objective is 95%
- So 58% of the budget goes on days when nothing is wrong, and 42% is left for incidents and changes
- Either improve normal Arabic quality, or accept that every Arabic incident stops Arabic releases
- Both are decisions for the service owner, made with the numbers, before the incident

#### [day1#budget-spenders] Four things spend a budget; only one of them is planned

*Who spends the budget*

- **Ordinary days.** The normal burn: Arabic quality loses 58% before anything goes wrong.
- **Incidents.** A two-day Arabic drop spent most of what was left this month.
- **Releases.** Every change risks some budget. This is the spending a team can choose.
- **Dependencies.** A database or a provider fails, and your users still feel it.

Today you measure what is left. Day 3 writes the policy that decides releases from it.

#### [day1#check-budget] How much budget is left?

*Checkpoint*

**Question:** Over 30 days the parcel assistant served 2,000,000 valid requests and 6,000 failed. The availability objective is 99.5%. What share of the error budget remains?

- A. 99.7%
- B. 0.3%
- C. 40%
- D. 167%

#### [day1#lab-1-3] Objectives and their budgets

Lab 1.3 · 25 min

Set objectives for the parcel assistant, compute the budget burned over a supplied month, find the worst week and measure how much of each budget an ordinary day spends.

[Open in Colab](https://colab.research.google.com/github/SDAIAAcademy/ae-403/blob/main/labs/D1_3_error_budgets.ipynb)

- [ ] Write the four objectives with their windows (5 min)
- [ ] Compute the budget and what the month burned (7 min)
- [ ] Find the week that burned most and why (5 min)
- [ ] Measure the normal burn of each budget (8 min)
- [ ] ✱ Stretch: Convert the availability budget into minutes of full outage and say why the minutes are only a guide

### Session 4: Objectives for multi-step tasks

#### [day1#s4] Objectives for multi-step tasks

*Session 4*

- Explain why per-call success hides failed tasks
- Define completion, cost and escalation indicators for a flow
- Set objectives a flow can be held to

Course map: Day 1 of 4, session 4 of 4

#### [day1#per-call-hides] Almost every call succeeds. How many customers get a booking?

*2,000 redelivery sessions*

- **98.9%** of model and tool calls succeeded
- **79.5%** of redelivery sessions booked a slot

One in five never got a booking. Retried tool errors succeed; sessions fail on calls that worked.

#### [day1#chain-of-steps] The parcel assistant's address change runs five steps, each needing the one before

*A chain of steps*

| Step | Success | Mean time |
| --- | --- | --- |
| verify_caller | 99.6% | 0.8 s |
| find_parcel | 99.8% | 0.4 s |
| check_address | 96.0% | 1.2 s |
| reroute | 99.2% | 2.9 s |
| confirm_change | 99.5% | 0.6 s |

Objectives for the flow: 95% of changes completed; the whole flow within 8 s for 95% of them.

#### [day1#chain-arithmetic] Does the flow complete 95%, within 8 s?

*The whole flow*

- **94.2%** completed: the product of the five, below the weakest step
- **5.9 s** mean time: the sum of the step means
- **8.8 s** p95 of the whole flow, measured end to end

> **Both missed: success multiplies and time adds.** 0.996 × 0.998 × 0.960 × 0.992 × 0.995 = 0.942. Adding the five step p95s gives 10.9 s: percentiles do not add.

#### [day1#chain-which-step] Improve the step that moves the objective you miss

*Which step to improve*

| Change | Completed | p95, whole flow |
| --- | --- | --- |
| Today | 94.2% | 8.8 s |
| check_address from 96% to 99% | 97.1% | 8.8 s |
| check_address retried once | 98.0% | 8.9 s |
| find_parcel from 99.8% to 100% | 94.4% | 8.8 s |
| reroute from 2.9 s to 1.5 s mean | 94.2% | 6.4 s |

Two objectives missed, two different steps: check_address for completion, reroute for time.

#### [day1#task-indicators] Three indicators describe a flow: completion, cost and hand-overs

*Indicators for a flow*

- **Completion.** Sessions that reached the goal, per language. 78.2% Arabic, 81.3% English.
- **Cost per completed task.** All tokens, including failed sessions, over completed ones: SAR 0.0133 a booking.
- **Escalation.** The session is handed over to a person: 8.1% Arabic, 7.2% English.

#### [day1#loops-cost] "Not that one either": how does this session end?

*One session*

- customer: Not that slot.
- tool call: `offer_slots(parcel, after=slot_3)`
- customer: Not that one either.
- tool call: `offer_slots(parcel, after=slot_4)`
- after 8 to 12 offers: 70% of looping sessions are abandoned

3% of sessions loop on slot offers and spend 10% of the tokens.

#### [day1#escalation-signal] Should the objective push escalations to zero?

*Handed to a person*

- No. A parcel held by customs cannot be rebooked online: escalating it is correct
- Measure the hand-over: every escalated session reaches a person, in its language, with the conversation attached

#### [day1#flow-objectives] An objective for a flow comes with its reason

*Objectives for the flow*

| Indicator | Objective | Reason |
| --- | --- | --- |
| Completion | 85% per language, 30 days | loops and timed-out confirmations are fixable; ineligible parcels are not |
| Cost per booking | SAR 0.012 or less | ending the loop removes most of the excess |
| Escalation | 9% or less, all handed over | the right answer for some parcels |

#### [day1#check-flow] Which indicator for the redelivery flow?

*Checkpoint*

**Question:** The head of digital customer services asks for one headline indicator for the redelivery booking flow on the monthly service review. Which do you propose?

- A. Share of successful model and tool calls
- B. Share of sessions that booked a slot, per language
- C. Share of sessions not escalated to a person
- D. Median session duration

#### [day1#lab-1-4] Indicators for the redelivery flow

Lab 1.4 · 25 min

Define completion, cost and escalation indicators for the redelivery booking flow from 2,000 recorded sessions, and show what per-call success hides.

[Open in Colab](https://colab.research.google.com/github/SDAIAAcademy/ae-403/blob/main/labs/D1_4_task_objectives.ipynb)

- [ ] Read the sessions and their steps (3 min)
- [ ] Per-call success against per-task completion (7 min)
- [ ] Cost per completed booking, with the loops (7 min)
- [ ] Escalation rate and objectives for the flow (8 min)
- [ ] ✱ Stretch: Find the step where most abandoned sessions stop, then compute the flow's completion and time as a chain of steps and name the step to improve

#### [day1#wrap-up] Three things to keep

*Day 1 · wrap-up*

- **Users, not probes.** Four of five incidents were invisible to the uptime check.
- **Every number has a slice and a sample.** Quality per language, with its interval.
- **Know the budget before you spend it.** Per objective: what is left, and how much an ordinary month spends.

#### [day1#next] Day 2: capacity and failure

*Next*

- Bring your objectives from Lab 1.3: Day 2 sizes the service to meet them at the busiest hour
- Optional reading: the Site Reliability Engineering (SRE) book chapters on handling overload and cascading failures

## Day 2: Capacity and failure

Capacity that survives a lost zone, admission limits, degraded modes and chaos experiments

#### [day2#title] Capacity and failure

*SDAIA Academy · Reliability Engineering for AI Services*

Day 2: Capacity that survives a lost zone, admission limits, degraded modes and chaos experiments

AI Engineering Track · 4 teaching days + capstone day · 4 sessions · 4 labs · AE-403

#### [day2#agenda] Capacity and failure

*Today*

- **Session 1 · Headroom and failure domains**: Capacity that still meets the objective after losing a zone, replicas spread across zones, and the shared parts that form a hidden failure domain
- **Session 2 · Admission control and shedding**: Admit what the engine can serve, queue little, shed the least important traffic first
- **Session 3 · Degraded modes**: A smaller fallback model and a cached-answer mode keep a minimum service; each one is measured and disclosed
- **Session 4 · Chaos experiments**: A hypothesis, a blast radius and an abort condition; dependency faults and a lost zone tested against the minimum service

#### [day2#review-day1] Which number goes on the objectives document?

*Review of Day 1*

**Question:** Over 30 days the parcel assistant's sampled quality was 97.8% in English and 95.9% in Arabic, 96.7% together. The objective is 95%. What do you report?

- A. 96.7%, within objective
- B. Each language against its own objective, with its remaining budget
- C. 97.8%, the higher of the two
- D. Nothing until every answer is graded

### Session 1: Headroom and failure domains

#### [day2#s1] Headroom and failure domains

*Session 1*

- Size replicas so the survivors of a lost zone carry the busiest hour
- Spread replicas across failure domains and price the extra capacity
- Find a shared dependency that forms a hidden failure domain

Course map: Day 2 of 4, session 1 of 4

#### [day2#busiest-hour] How many copies of the engine does the busiest hour need?

*Today's fleet*

> **Recap.** A replica is one running copy of the engine. Its goodput counts only requests that met both latency thresholds, measured at its operating point: here 16 requests in flight, that is, being served at once.

- **2.13** good requests a second per replica
- **7.64** requests a second at the busiest hour; the team adds 25% headroom
- **5** replicas: 7.64 x 1.25 / 2.13, rounded up

With every replica up, the busiest hour leaves a 39% margin.

#### [day2#failure-domain] A failure domain is everything that one fault takes down

*What fails together*

- **A node.** One machine and its accelerators: a disk, driver or power supply fails.
- **A zone.** Part of a data centre with its own power, cooling and network.
- **A pool.** Nodes sharing one accelerator model or driver version: one bad update hits all.
- **A shared part.** An index, a database or a provider that every replica needs.

Headroom is real only if it survives the largest domain you can lose.

#### [day2#zone-loss-arithmetic] Can the busiest hour lose a zone?

*Five replicas in two zones*

| Zone lost | Replicas left | Capacity left | Share of the busiest hour |
| --- | --- | --- | --- |
| none | 5 | 5 x 2.13 = 10.65 | 139% |
| zone-b (2 replicas) | 3 | 3 x 2.13 = 6.39 | 84% |
| zone-a (3 replicas) | 2 | 2 x 2.13 = 4.26 | 56% |

Below 100%, the busiest hour does not fit: neither zone can be lost.

#### [day2#zone-loss-replay] With 84% of the capacity needed, how many requests are in time?

*The busiest hour, replayed on the survivors*

| Zone lost | Requests a second per replica | Tracking within 1.5 s |
| --- | --- | --- |
| none | 1.53 | 99.6% |
| zone-b | 2.55 | 7.6% |
| zone-a | 3.82 | 2.0% |

Past its goodput a replica's queue grows without end, so nearly every request misses, not only the extra ones.

#### [day2#n-minus-one] Size so the survivors of the largest loss carry the busiest hour

*Sizing for a loss*

- 7.64 / 2.13 = 3.6, so 4 replicas must remain after any zone is lost
- Two zones: each must hold 4, so 8 replicas. Three zones: each holds 2, so 6
- Four equal zones: 2 each, so 8: more zones do not always cost less
- A second rule for normal days: with every zone up, use at most 80% of goodput. All three pass

#### [day2#zones-cost] What does surviving a zone cost?

*The price*

| Placement | Replicas | Load after a loss | SAR a month |
| --- | --- | --- | --- |
| today: 3 + 2 | 5 | 179% | 162,000 |
| 2 + 2 + 2 | 6 | 90% | 194,400 |
| 4 + 4 | 8 | 90% | 259,200 |
| 3 + 3 + 3 | 9 | 60% | 291,600 |

A replica-hour costs SAR 45 (course figure); a month is 720 hours. Load after a loss = busiest hour / survivors' goodput.

#### [day2#queue-tail] The survivors run at 90% of goodput. Is the objective safe?

*Three zones of two, one lost*

- Not quite: 94.4% of tracking within 1.5 s, against an objective of 95%
- Goodput was measured at a steady 16 in flight; real arrivals come in bursts
- Near 100% lies the knee: the load beyond which waiting grows much faster than traffic
- So the design holds only if the gateway refuses some requests (Session 2), or with more replicas

#### [day2#spread-replicas] Spread is a scheduling rule, checked, not a hope

*Spreading replicas*

With no rule, a scheduler may place four of six replicas in one zone after a restart, and the sizing is gone.

```
# file: part of the engine's deployment
topologySpreadConstraints:
  - maxSkew: 1                              # zones differ by at most one replica
    topologyKey: topology.kubernetes.io/zone
    whenUnsatisfiable: DoNotSchedule        # refuse a placement that breaks the spread
    labelSelector: {matchLabels: {app: assistant-engine}}
```

#### [day2#hidden-domain] A part in one zone is a failure domain that every replica shares

*Shared parts*

| Part | Zone | Needed for | If its zone is lost |
| --- | --- | --- | --- |
| retrieval index | zone-a | help | saved answers only, for part of the help questions |
| tracking database primary | zone-b | tracking | tracking stops until a copy takes over (a failover) |
| quality grading queue | zone-c | monitoring | users unaffected; the quality indicator goes blind |

Spreading replicas does not spread the index: losing zone-a breaks help answers on every replica.

#### [day2#capacity-standard] A capacity standard names the loss it survives

*The standard you set*

```
# file: Capacity standard
measure:       load test per replica, real language mix, every engine or model change
operate:       16 in flight per replica, never more
size:          survivors of the largest zone carry the busiest hour; all zones up <= 80% of goodput
spread:        replicas across three zones, at most one replica of difference
dependencies:  every part on the request path in two zones, or a tested way to do without it
review:        monthly, and before any planned sale or campaign
```

#### [day2#check-zone] Place the replicas

*Checkpoint*

**Question:** Each replica serves 2.0 good requests a second and the busiest hour is 7.0 requests a second. The survivors of a lost zone must carry the busiest hour. What is the smallest placement in three zones?

- A. 2 replicas in each zone, 6 in all
- B. 2, 2 and 1 replicas, 5 in all
- C. 3 replicas in each zone, 9 in all
- D. 4 replicas in each of two zones

#### [day2#lab-2-1] Capacity after losing a zone

Lab 2.1 · 25 min

Replay the busiest hour on the replicas that survive the loss of a zone, size and price a placement that survives any one zone, and find the single-zone parts every replica shares.

[Open in Colab](https://colab.research.google.com/github/SDAIAAcademy/ae-403/blob/main/labs/D2_1_failure_domains.ipynb)

- [ ] Read the capacity standard and the busiest hour (4 min)
- [ ] Lose a zone and replay the busiest hour on the survivors (6 min)
- [ ] Size the fleet for the loss of one zone (7 min)
- [ ] Find the failure domain that every replica shares (8 min)
- [ ] ✱ Stretch: Price three replicas per zone against two and write the decision for the service owner

### Session 2: Admission control and shedding

#### [day2#s2] Admission control and shedding

*Session 2*

- Set a concurrency cap from the operating point
- Rank traffic into priority classes with a reason
- Show by replay that priority traffic keeps its objective

Course map: Day 2 of 4, session 2 of 4

#### [day2#no-admission] A surge hits one replica, and every request is let in

*Nobody is refused*

Twenty minutes; the ten-minute spike reaches about 1.5 times its goodput.

- **3.4%** of tracking requests within 1.5 s
- **7 min** first-token p95, for every kind of traffic

The engine admits everything, its memory overflows, and requests are computed twice.

#### [day2#admission-first] Admission control lets in only what the engine can serve

*In front of the engine*

1. **Arrive** with a priority
2. **Queue** short, one per priority
3. **Release** highest priority first, as a place frees
4. **Shed** a full queue refuses at once

> **The cap** is how many requests may be in flight: the operating point, 16 per replica.

#### [day2#priority-classes] Priority classes come from what the user is doing, not from who shouts

*Who goes first*

| Class | Traffic | Promise |
| --- | --- | --- |
| P1 | tracking a parcel out for delivery | first token within 1.5 s for 95% |
| P2 | general help questions | 1.5 s for 95%, or a clear "try shortly" |
| P3 | staff summaries of complaint threads | within 30 s, deferrable in a surge |

#### [day2#cap-not-enough] What does a cap of 16 do for tracking?

*The surge, replayed*

| Configuration | P1 met | P2 met | P2 shed | P3 shed |
| --- | --- | --- | --- | --- |
| none | 3.4% | 4.5% | 0% | 0% |
| cap of 16, equal queues | 80.4% | 8.3% | 18% | 65% |
| cap, P3 limited to 2, short P2 queue, 1 s P2 deadline | 96.3% | 70.7% | 29% | 67% |

A cap protects the engine; priorities protect the customers.

#### [day2#shed-early] Shed early and cheaply, with a message the user understands

*How to refuse*

- A request shed at the gateway costs microseconds and returns at once
- A request that times out in the engine used capacity and still failed
- Tell the user in their language: "The parcel assistant is busy; try again in a minute"

#### [day2#queue-bound] The promise is 1.5 s. How many may wait?

*Waiting in line*

- At its cap, a replica starts one request as another ends: about 2.13 a second
- The third in line waits about 3 / 2.13 = 1.4 s, plus 0.21 s to its first token: 1.6 s
- So the third fails anyway: a longer queue only stores failures

> **Size each queue from its class's promise.** Lab 2.2 drops P2 after 1 s; P3 may wait 30 s.

#### [day2#shed-counts] A shed request is a bad event. What did one surge cost?

*The bill*

- Day 1's indicator counts a refusal as a failure. The month's availability budget is 17,211 requests
- On one replica, the 20-minute surge shed 480 P2 and 322 P3 requests
- P2 on all five replicas: 5 x 480 = 2,400, or 14% of the month's budget
- With P3: 5 x 802 = 4,010, or 23%. Deferring P3 is free only if it still meets 30 s

> **Shedding chooses whose budget to spend.** It does not make overload free.

#### [day2#check-shed] Which traffic do you shed first?

*Checkpoint*

**Question:** During the sale-day surge the parcel assistant's replicas are at their cap. Which traffic should the gateway shed first?

- A. The most recent arrivals, whatever their class
- B. Tracking requests, because they are the most numerous
- C. Staff summaries of complaint threads
- D. Arabic requests, because their prompts are longer

#### [day2#lab-2-2] A cap and priority shedding

Lab 2.2 · 25 min

Add a concurrency cap and three priority classes in front of the engine, then replay the overload trace and check that priority traffic still meets its objective.

[Open in Colab](https://colab.research.google.com/github/SDAIAAcademy/ae-403/blob/main/labs/D2_2_admission_shedding.ipynb)

- [ ] Replay the overload trace with no admission control (4 min)
- [ ] Add the concurrency cap and a bounded queue (7 min)
- [ ] Add priority classes and shed from the lowest (7 min)
- [ ] Check each class against its objective (7 min)
- [ ] ✱ Stretch: Shed by deadline: drop a queued request that can no longer meet its objective

### Session 3: Degraded modes

#### [day2#s3] Degraded modes

*Session 3*

- Design degraded modes with entry and exit conditions
- Measure answer quality in each mode by language
- Keep personal answers out of any cache and tell users plainly

Course map: Day 2 of 4, session 3 of 4

#### [day2#degraded-ladder] A degraded mode keeps a smaller service alive when a part fails

*When a part fails*

1. **Full**: model and retrieval (normal)
2. **Fallback**: a smaller model (engine overloaded or down)
3. **Cache**: answers saved earlier (retrieval or model down)
4. **Template**: tracking API only (no model at all)

#### [day2#fallback-fails-arabic] Can the smaller model stand in for the full one?

*Quality per mode*

The minimum service here: at least 85% of answers pass, in each language.

| Item | Value |
| --- | --- |
| Full, English | 98.3% |
| Full, Arabic | 89.5% |
| Fallback, English | 87.1% |
| Fallback, Arabic | 72.6% |

In English only. Averaged, it passes 79.6%: the number that would have been reported.

#### [day2#cache-rules] Which saved answers may the cache serve?

*137 saved answers*

- **Never personal.** 9 of 137 named a customer, a parcel and a street. Refused.
- **Never stale.** 7 were older than their help article. Refused.
- **The rest is right.** Every answer served passed. 63% of Arabic and 58% of English help questions found one.

#### [day2#route-by-language] Route degraded traffic by language when the modes differ by language

*Routing*

| Engine down | Route | Pass rate, tracking included |
| --- | --- | --- |
| English help | fallback, then cache | 87.1% |
| Arabic help | cache first, then fallback | 91.1% |
| Tracking | tracking API template, no model | all answered |

#### [day2#disclose-mode] Every degraded answer says so, in the user's language

*Responsible use*

**Customer:** What is the fee for a registered letter in City C6?

**Parcel assistant, cache mode:** The parcel assistant is answering from saved answers: details may not reflect the latest updates. *Then the saved answer.*

**Parcel assistant, fallback mode:** The parcel assistant is running in reduced mode: this answer may be less complete than usual. *Then the smaller model's answer.*

**المساعد، الإجابات المحفوظة:** يجيب المساعد حاليًا من إجابات محفوظة، وقد لا تعكس التفاصيل آخر التحديثات.

#### [day2#mode-entry-exit] Enter a mode on a held signal; leave after a longer healthy spell

*Mode changes*

```
# file: Degraded modes: entry and exit (course example)
fallback  enter: 3 failed health checks in 30 s, or first-token p95 > 5 s for 2 min
          leave: healthy for 10 min; 10% of help traffic back first, then all
cache     enter: retrieval errors > 20% for 1 min;  leave: < 1% for 5 min
template  enter: engine and fallback both down;   leave: either healthy for 10 min
```

Modes that switch every minute confuse users and hide the cause.

#### [day2#degraded-budget] The engine is down: how long does the budget last?

*Modes and the budget*

- **200×** availability burn with no mode: 100% fail ÷ 0.5%
- **3×** the most quality burn of a mode that keeps the 85% minimum: 15% ÷ 5%
- **3.6 h · 10 d** how long a 30-day budget lasts at 200× and at 3×

A degraded mode spends the quality budget slowly; an outage spends availability fast.

#### [day2#check-mode] The fallback passes overall

*Checkpoint*

**Question:** The release engineer reports that the fallback model passes 84% of the test set, against a minimum service of 85%, "close enough to ship". English passes 92%, Arabic 79%. What do you decide?

- A. Ship it: 84% is within a point
- B. Remove the fallback mode entirely
- C. Lower the minimum service to 80%
- D. Use it for English; route Arabic to the cache first and measure again

#### [day2#lab-2-3] Fallback model and cached answers

Lab 2.3 · 25 min

Configure a smaller fallback model and a cached-answer mode, route by health signals, measure quality in each mode by language and keep personal tracking answers out of the cache.

[Open in Colab](https://colab.research.google.com/github/SDAIAAcademy/ae-403/blob/main/labs/D2_3_degraded_modes.ipynb)

- [ ] Grade the full mode on the question set (4 min)
- [ ] Grade the fallback model by language (6 min)
- [ ] Build the cached-answer mode and its refusal rule (7 min)
- [ ] Route by health signals and disclose the mode (8 min)
- [ ] ✱ Stretch: Set the cache freshness limit from how often help articles change

### Session 4: Chaos experiments

#### [day2#s4] Chaos experiments

*Session 4*

- Write a chaos experiment as a falsifiable hypothesis
- Inject dependency failures and measure the minimum service
- Test a capacity design by losing a zone at the busiest hour

Course map: Day 2 of 4, session 4 of 4

#### [day2#chaos-method] A chaos experiment tests a hypothesis that could be false

*Breaking things on purpose*

1. **Steady state** normal service, measured
2. **Hypothesis** the minimum service holds
3. **Inject** one fault, on a small share of traffic: the blast radius
4. **Compare** or stop, on an abort condition

Chaos Mesh (in a cluster) or Toxiproxy (on a connection) inject faults; the lab's simulator follows the same method.

#### [day2#retrieval-outage] Retrieval is down. What do customers still get?

*First fault: no retrieval*

|  | Tracking answered | Help answered | Silent failures |
| --- | --- | --- | --- |
| cache on | 100% | 64.8% | 0 |
| cache off | 100% | 0% | 2,377 |

With the cache, the outage costs answers, not errors: the other help questions get a plain "not available now".

#### [day2#timeout-length] How long should a client wait before the fallback?

*Second fault: a silent provider*

Minimum service: p95 within 5 s.

| Item | Value |
| --- | --- |
| 3 s timeout | 3.9 s p95 |
| 6 s timeout | 6.9 s p95 |
| 10 s timeout | 10.9 s p95 |

Every request waits the full timeout before the fallback starts. Only 3 s keeps the minimum service.

#### [day2#retry-storm] A slow service, and clients that try again: what happens?

*Clients ask again*

- Each retry adds load when the service has least to give: a retry storm can outlive the fault
- In a chaos experiment, keep clients as they really behave, or the result is kinder than production

#### [day2#zone-loss-hypothesis] The best chaos experiment tests the design you just made

*Third fault: a lost zone*

- **Hypothesis.** With three zones of two, losing any one zone at the busiest hour keeps 95% of tracking within 1.5 s.
- **Abort if.** Tracking within 1.5 s falls below 90% for one minute, in the real service behind a flag.

Blast radius: start with one replica's share, not a whole zone.

#### [day2#zone-loss-results] Does the hypothesis hold?

*After losing zone-a*

| Placement | Tracking within 1.5 s | Help within 1.5 s | Help shed |
| --- | --- | --- | --- |
| today, 3 + 2, gateway | 81.1% | 33.5% | 66.5% |
| 2 + 2 + 2, no gateway | 94.4% | 95.0% | 0% |
| 2 + 2 + 2, gateway | 98.2% | 93.3% | 6.7% |

Yes, with the gateway: it is part of the capacity design, and help questions pay for it.

#### [day2#minimum-service] Write the minimum service as numbers a test can check

*The standard you set*

```
# file: Minimum service
tracking answered:          >= 95%, any single dependency down
tracking after a lost zone: >= 95% within 1.5 s at the busiest hour; help is shed first
help questions:             answered, or declined in the user's language; never a raw error
degraded answer quality:    >= 85% per language, measured per mode
p95 latency in any mode:    <= 5 s (so the provider timeout is 3 s)
```

#### [day2#check-zone-chaos] What did the experiment show?

*Checkpoint*

**Question:** The hypothesis: after losing any one zone, 95% of tracking requests get a first token within 1.5 s. Without the gateway, 94.4% do; with it, 98.2% do and 6.7% of help questions are shed. What do you record?

- A. The placement fails: add a third replica to each zone
- B. The placement holds with the gateway; record the shed help questions as its cost
- C. The gateway is not needed: 94.4% is close enough to 95%
- D. The placement holds and no user notices the loss

#### [day2#lab-2-4] Outage, timeout and a lost zone

Lab 2.4 · 25 min

Inject a retrieval outage and a provider timeout into the simulated service, then lose a zone at the busiest hour, and check that the minimum service holds in each.

[Open in Colab](https://colab.research.google.com/github/SDAIAAcademy/ae-403/blob/main/labs/D2_4_chaos.ipynb)

- [ ] Write the hypothesis and the minimum service (4 min)
- [ ] Retrieval outage: does the cached mode hold? (6 min)
- [ ] Provider timeout: does the fallback take over? (6 min)
- [ ] Zone loss: does the minimum service hold on the survivors? (9 min)
- [ ] ✱ Stretch: Write the hypothesis, minimum service and abort condition for losing the zone that holds the tracking database

#### [day2#wrap-up] Three things to keep

*Day 2 · wrap-up*

- **Survive the largest loss.** Replicas spread so a lost zone still carries the busiest hour, at a known price.
- **Decide who waits.** Priority classes and early shedding protect the users at the door.
- **Measure every mode.** Per language, disclosed, tested with injected faults and a lost zone.

#### [day2#next] Day 3: incidents and release policy

*Next*

- Session 2 is a game day without AI: incident lead, operator and scribe
- Optional reading: the Site Reliability Engineering (SRE) workbook chapters on alerting on service level objectives and its example policy for releases

## Day 3: Incidents and release policy

Burn-rate alerts on quality, incident leadership, error-budget policy for releases and blameless learning

#### [day3#title] Incidents and release policy

*SDAIA Academy · Reliability Engineering for AI Services*

Day 3: Burn-rate alerts on quality, incident leadership, error-budget policy for releases and blameless learning

AI Engineering Track · 4 teaching days + capstone day · 4 sessions · 4 labs · AE-403

#### [day3#agenda] Incidents and release policy

*Today*

- **Session 1 · Finding silent regressions**: A quality budget burns silently; multi-window burn-rate alerts, sliced by language, find it in minutes
- **Session 2 · Running an incident**: Roles, a decision log, mitigation before diagnosis, and personal data handled through the breach procedure
- **Session 3 · Error-budget policy for releases**: The policy that runs on the remaining budget over a quarter: change classes, freezes and thaws, exceptions, dependency burn and a release gate that logs its reasons
- **Session 4 · Learning from incidents**: Blameless reviews find contributing factors, own the actions and turn the cases into tests

#### [day3#review-day2] Which degraded mode for Arabic help questions?

*Review of Day 2*

**Question:** The engine is down. The fallback model passes 87% of English and 73% of Arabic test questions; the cache answers 63% of Arabic help questions, all correctly. The minimum service is 85% per language. What do Arabic help questions get?

- A. The fallback model, like English
- B. An apology for every Arabic question
- C. The cache first, the fallback on a miss, both disclosed
- D. The full cache, including saved tracking answers

### Session 1: Finding silent regressions

#### [day3#s1] Finding silent regressions

*Session 1*

- Compute burn rate on a quality indicator
- Build a multi-window, multi-burn-rate alert
- Locate a regression in time and in a slice

Course map: Day 3 of 4, session 1 of 4

#### [day3#silent-regression] A model update can fail one language without a single error

*The day after an update*

- Every request returns 200, latency is normal, the probe is green
- About 40% of Arabic answers fail; English is unchanged: a silent regression
- Only the sampled quality indicator moves, and only in its Arabic slice

- **The replayed day.** `replay_day.csv`: 288 five-minute slots. Version 2.4 of the parcel assistant goes out at slot 130.

#### [day3#burn-rate] How much of a month's budget goes in one hour?

*Burn rate*

Burn rate = error rate in the window ÷ (1 − objective).

- **1×** spends the 30-day budget in 30 days
- **6×** spends 5% of it in 6 hours
- **14.4×** spends 2% of it in one hour

With a 95% quality objective, 14.4× means 72% of answers failing.

#### [day3#two-windows] A multi-window alert fires only when a long and a short window both burn

*When to wake somebody*

> **Recap.** A paging alert wakes the engineer on call; a ticket waits for working hours.

```
# file: Lab 3.1
def fires(g, long, short, rate):
    lw = U.burn_rate(g.bad, g.graded, 0.95, long)
    sw = U.burn_rate(g.bad, g.graded, 0.95, short)
    return (lw > rate) & (sw > rate)
```

- Without the short window, the alert keeps firing for hours after the fix
- Without the long one, a single bad five minutes pages someone

#### [day3#when-it-fires] Which alert fires, and how soon?

*The day, replayed*

| Alert | All traffic | Arabic slice |
| --- | --- | --- |
| fast page: 1 h and 5 min at 14.4× | never | never |
| slow page: 6 h and 30 min at 6× | never | after 255 min |
| quality: 1 h and 5 min at 6× | never | after 35 min |

After the update Arabic burns at about 8×, English at about 0.6×, all traffic at about 5×.

#### [day3#locate-regression] Put the change log next to the slice

*Locating it*

- slot 40: help index refresh (English)
- slot 130: model update: assistant-v2.4
- slot 210: gateway configuration

- Arabic 30-minute error rate above 10% from slot 131 on
- A step change right after a release points at the release
- The English slice did not move: the change is language-specific

#### [day3#alert-as-code] The alert is code in the repository, reviewed like code

*The rule*

```
# file: Prometheus rule (Lab 3.1)
- alert: AssistantArabicQualityBurn
  expr: (assistant:quality_bad:ratio_rate1h{lang="ar"} > (6 * 0.05))
    and (assistant:quality_bad:ratio_rate5m{lang="ar"} > (6 * 0.05))
  labels:
    severity: page
```

#### [day3#check-averaged] Why did the alert stay silent?

*Checkpoint*

**Question:** After v2.4, about 40% of Arabic answers fail and English is unchanged. Arabic is 60% of traffic. The 6× quality alert on all traffic never fires. Why?

- A. Too few answers are graded to see it
- B. The English slice keeps the combined burn rate near 5×, below the threshold
- C. The five-minute window is too short
- D. The 95% objective is too strict

#### [day3#lab-3-1] A burn-rate alert on quality

Lab 3.1 · 25 min

Build a burn-rate alert on the sampled quality indicator and locate the regression in a replayed day, first on all traffic and then by language.

[Open in Colab](https://colab.research.google.com/github/SDAIAAcademy/ae-403/blob/main/labs/D3_1_quality_burn_rate.ipynb)

- [ ] Quality burn rate per five minutes (5 min)
- [ ] Two windows and two burn rates (7 min)
- [ ] Replay the day: when does it fire? (5 min)
- [ ] Slice by language and locate the regression (8 min)
- [ ] ✱ Stretch: Write the alert as a Prometheus rule and count its pages over the month

### Session 2: Running an incident

#### [day3#s2] Running an incident

*Session 2*

- Run an incident in three roles with a decision log
- Mitigate before diagnosing
- Decide on breach notification from the facts

Course map: Day 3 of 4, session 2 of 4

#### [day3#declare-early] Declare early: closing a small incident costs less than starting late

*Declaring*

- Declare when a paging alert fires on an objective's indicator
- Declare when users can see the fault, or personal data may be exposed
- Declare when a second team must help, or an hour has not solved it
- Declaring names a lead and opens the log

#### [day3#three-roles] Three roles keep deciding, doing and recording apart

*Incident roles*

- **Incident lead.** Decides and sets priorities. Talks to the service owner. Does not type commands.
- **Operator.** Carries out the decision and reports what the system shows.
- **Scribe.** Keeps the decision log: minute, role, decision, reason.

#### [day3#mitigate-first] What does it cost to look for the cause first?

*The first rule*

> **Recap.** To mitigate is to stop the harm, cause known or not. A rollback returns to the version before.

- **5 min** to mitigate when the lead rolls back first: 32 exposed answers
- **35 min** when the team diagnoses first: 56 exposed answers

Mitigate first; diagnose on a copy. A rollback can be undone; a wrong answer already received cannot.

#### [day3#mitigation-options] Choose the reversible step that stops the harm with the fewest side effects

*Choosing a mitigation*

- Roll back the last change: the first choice when a change came just before the alert
- Move one slice to a degraded mode of Day 2, such as Arabic to the fallback
- Turn off one feature, or drain one zone, for a local fault
- Add capacity only when the cause is load: it does not fix a bad model

#### [day3#decision-log] Every decision gets a minute, an owner and a reason

*The log of one incident*

| T+ | Role | Decision | Reason |
| --- | --- | --- | --- |
| 1 | lead | declare | quality alert; release 35 minutes earlier |
| 5 | lead | roll back v2.4 | complaints confirm impact; only recent change; reversible |
| 10 | lead | page the data protection officer (DPO) | a customer saw another customer's address |
| 40 | lead | notify SDAIA | names and addresses exposed: harm likely |

#### [day3#status-updates] What do people outside the room hear?

*Communication*

- One owner sends the updates, so the lead keeps deciding
- Each update says what users see, what is being done and when the next update comes
- Customer services need words for callers, in Arabic and English
- Keep the promised rhythm, even when there is no news

#### [day3#breach-procedure] A customer read somebody else's address. What now?

*Personal data in an answer*

> **Recap.** Personal data that reaches the wrong person is a personal data breach. Handling it takes four steps.

1. **Contain** stop the exposure: the rollback
2. **Assess** which data, how many people, likely harm, with the DPO
3. **Notify** SDAIA within 72 hours of awareness, if harm is expected
4. **Document** the notice, the actions, the lessons

#### [day3#awareness-clock] At which minute does the clock start?

*The 72-hour clock*

- Release 35 minutes before the page; page at T+0; a customer's report at T+9; root cause later
- At T+9: awareness came when a customer reported another person's address
- Waiting for the root cause spends the clock on the wrong question
- Preserve the evidence before the rollback overwrites the logs you will need

#### [day3#lead-hand-over] Hand over the lead out loud, and log it

*Hand-over*

- A long incident outlasts a shift, so the lead changes at least once
- The outgoing lead states the impact, the mitigation, open decisions and the next update time
- The new lead accepts out loud; the scribe logs it

#### [day3#incident-over] An incident ends on written conditions, not when the room goes quiet

*Closing*

- The indicator is back within objective for an agreed spell, such as an hour
- The breach assessment and any notice have an owner and a date
- Users and customer services have had a final update
- The log is closed, and the review has an owner and a date

#### [day3#check-first-action] Order the first actions

*Checkpoint*

**Question:** The Arabic quality alert pages you; v2.4 went out 35 minutes ago. Put the first four actions in order.

*Put these in the right order*

- Start root-cause analysis
- Roll back to v2.3
- Declare the incident and assign the roles
- Page the data protection officer once personal data is reported

#### [day3#lab-3-2] Game day: a model-update regression

Lab 3.2 · 25 min

Run a game day on a model-update regression as incident lead, operator and scribe, without AI assistance, keeping a decision log and deciding on breach notification.

[Open in Colab](https://colab.research.google.com/github/SDAIAAcademy/ae-403/blob/main/labs/D3_2_game_day.ipynb)

- [ ] Read the roles and the first page (3 min)
- [ ] Detect and declare: first decisions (6 min)
- [ ] Mitigate: choose and apply the action (7 min)
- [ ] Personal data in answers: the breach decision (5 min)
- [ ] Close and hand over the log (4 min)
- [ ] ✱ Stretch: Rerun the drill with a different first action and compare time to mitigate

### Session 3: Error-budget policy for releases

#### [day3#s3] Error-budget policy for releases

*Session 3*

- Decide a release from its change class and the remaining budget of each objective it touches
- Run freezes and thaws over a quarter, with exceptions and burn caused by dependencies
- Automate the policy as a release gate that logs a reason for every decision

Course map: Day 3 of 4, session 3 of 4

#### [day3#release-policy] An error budget policy decides each release from what is left

*May this release go?*

> **Recap.** A canary gives a release to a small share of users first, and watches it.

| Lowest remaining budget among the objectives the change touches | Decision |
| --- | --- |
| 50% or more | go |
| 25% to 50% | go behind a canary |
| below 25% | freeze: only security and reliability fixes go |

Remaining budget = 1 - bad events / allowed events, over the 30 days before the decision.

#### [day3#change-classes] Each class of change is charged to the objectives it can harm

*Change classes*

| Class | Example | Charged to |
| --- | --- | --- |
| prompt, index | a new English greeting; an Arabic index refresh | quality of its language |
| model | model v2.6 for all languages | quality, both languages; first token |
| engine | a larger batch, a scheduler upgrade | first token; availability |
| config | new gateway rate limits | availability |
| security, reliability fix | a gateway patch; the fix for an incident | none: they go during a freeze |

#### [day3#five-requests] Apply the policy: which of these may go?

*Day 1's month, five requests*

Budget left: availability 64%, first token 54%, English quality 57%, Arabic quality 19%.

| Request | Touches | Decision |
| --- | --- | --- |
| RR-1 new model v2.5 | quality ar, en; first token | freeze (19% left) |
| RR-2 shorter English prompt | quality en | go (57%) |
| RR-3 larger engine batch | first token, availability | go (54%) |
| RR-4 gateway security patch | availability | go (exempt) |
| RR-5 Arabic index refresh | quality ar | freeze (19%) |

The policy has frozen the change most likely to fix Arabic.

#### [day3#freeze-thaw] Who lifts the freeze, and when?

*Arabic quality over the quarter*

- **44%** left on day 74, when R-05 breaks Arabic digits
- **21%** on day 76: frozen
- **26%** on day 105: open again, behind a canary

Nobody lifts it: day 74 leaves the 30-day window on day 105. A freeze after a large incident lasts about a month.

#### [day3#quarter-log] The same model update was asked for three times

*Five of the quarter's requests*

| Request | Day | Class | Decision and reason |
| --- | --- | --- | --- |
| R-05 Arabic index refresh | 72 | index | canary: Arabic quality 44% left |
| R-06 model v2.6 | 78 | model | freeze: Arabic quality 15% left |
| R-07 restore digit normalisation | 80 | reliability | go: the fix for INC-0815 |
| R-09 model v2.6 | 95 | model | freeze: Arabic quality 15% left |
| R-11 model v2.6 | 108 | model | canary: Arabic quality 45% left |

#### [day3#exceptions] Exceptions are written in advance, and there are few

*Exceptions*

- **Security fixes** go during a freeze: the risk of waiting is larger
- **Reliability fixes** go when they name the incident they fix and bring a test that failed before
- **Burn caused by a dependency** has a rule of its own (next slide)
- **Anything else** goes to the executive named in the policy, with evidence

#### [day3#dependency-burn] Another team's database spent our budget. Are we frozen?

*A failover on day 61*

- **20%** availability left on day 63, counting the tracking database failover
- **84%** left for the parcel assistant's own changes, without that failover

Not frozen, because the owning team froze its own releases. R-03, a gateway change, is judged on the 84% and goes.

Users felt the failover, so it still counts in the objective.

#### [day3#big-incident-review] An incident that spends over 20% of a budget gets a review with a first-priority action

*Large incidents*

| Incident | Objective | Share of a 30-day budget | Review with action |
| --- | --- | --- | --- |
| INC-0802 database failover | availability | 64% | yes |
| INC-0815 Arabic index refresh | quality, Arabic | 30% | yes |
| INC-0838 two campaign evenings | first token | 17% | no |

#### [day3#gate-as-policy] A release gate is the policy, run by the pipeline

*The standard you set*

```
# file: release gate, one step of the pipeline
read:      remaining budget per objective, 30 days before today, from the metrics store
exclude:   bad events of dependency incidents whose owner froze its releases
charge:    the objectives of the change's class
decide:    go | canary | freeze, from the lowest remaining budget
log:       request, day, decision, reason, budgets read; posted to the release ticket
override:  only by the executive named in the policy, logged with the evidence
```

#### [day3#check-release] A failover spent the budget; may this change go?

*Checkpoint*

**Question:** Another team's database failover spent 70% of the parcel assistant's availability budget; that team froze its own releases. Without the failover, 80% would be left. The parcel assistant's team asks to release a gateway change charged to availability. What does the policy decide?

- A. Go: judge the change on the 80% its own releases can affect
- B. Freeze: availability has 10% of its budget left
- C. Go behind a canary because the budget is uncertain
- D. Go, and remove the failover from the objective's history

#### [day3#lab-3-3] The release policy over a quarter

Lab 3.3 · 25 min

Run the postal operator's error-budget policy over a quarter of budgets and eleven release requests: rolling remaining budget, freeze and thaw, a dependency outage and a gate that logs every decision.

[Open in Colab](https://colab.research.google.com/github/SDAIAAcademy/ae-403/blob/main/labs/D3_3_release_policy.ipynb)

- [ ] Read the policy and the quarter (3 min)
- [ ] Decide one request from its class and its budgets (7 min)
- [ ] Roll the budget day by day: when does the freeze start and end? (7 min)
- [ ] Burn caused by a dependency (4 min)
- [ ] The gate as code: a decision and a reason for every request (4 min)
- [ ] ✱ Stretch: Write the escalation line of the policy for a disputed freeze

### Session 4: Learning from incidents

#### [day3#s4] Learning from incidents

*Session 4*

- Write a blameless timeline and contributing factors
- Write corrective actions with an owner and a test
- Turn an incident's failing cases into a regression test

Course map: Day 3 of 4, session 4 of 4

#### [day3#review-triggers] Set the review triggers before the incident, so nobody argues after it

*When to write a review*

- User-visible harm above a threshold, such as 20% of one budget
- Any loss or exposure of data, as in the game day's incident, INC-0731
- Any on-call intervention: a rollback, a drained zone or a mode switch
- A fault that a person reported before monitoring did

#### [day3#blameless] A blameless review asks what made the error easy, not who made it

*Writing without blame*

- **Blame.** "The engineer did not test Arabic."
- **A contributing factor.** "The evaluation set had no Arabic tracking questions and no Eastern Arabic digits."

A factor is a condition of the system that somebody can change.

#### [day3#contributing-factors] Five conditions made the incident possible

*INC-0731*

1. The offline evaluation set had no Arabic tracking questions
2. The v2.4 prompt template dropped digit normalisation
3. The tracking lookup fell back to the nearest parcel instead of refusing
4. The release went to everyone at once, with no quality gate
5. On-call had no written authority to roll back

#### [day3#impact-in-numbers] State the impact in counts and minutes, not adjectives

*The impact section*

- **1,900** wrong Arabic answers between release and rollback
- **40** answers exposed another customer's name and address; 37 customers affected
- **49 min** from release to rollback: 35 before the page, 14 after

Add the share of each budget spent, from the month's valid events: the number the release policy reads.

#### [day3#owned-actions] A corrective action has an owning role, a date and a check

*What changes now*

| Action | Owner | Days | Done when |
| --- | --- | --- | --- |
| Normalise digits in the gateway | model platform | 7 | unit test with Eastern Arabic digits passes |
| Lookup refuses inexact matches | tracking API team | 7 | unknown number returns "not found" |
| Every model release through a canary with an Arabic quality gate | release engineer | 21 | pipeline refuses a release without a verdict |

#### [day3#actions-to-closure] A review is finished when its actions are closed, not when it is written

*Following through*

- Each action becomes a ticket in the owning team's queue, linked from the review
- The reliability lead checks open actions weekly and reports late ones
- An action closes only when its check passes
- A repeat with an open action is a finding about the process

#### [day3#case-to-test] The incident's cases become a regression test

*From case to test*

```
# file: Lab 3.4
def check_case(answer, case):
    a = U.normalise_digits(answer)
    problems = []
    if case["asked_parcel"] not in a:
        problems.append("does not name the parcel asked about")
    if [p for p in U.PARCEL_RE.findall(a) if p != case["asked_parcel"]]:
        problems.append("names another customer's parcel")
    return problems
```

v2.4 passes 0 of 12 cases; v2.4.1 passes 12 of 12. It must fail on the broken version, or it proves nothing.

#### [day3#review-template] Every review has the same five parts

*The standard you set*

- **Timeline.** from the decision log, in minutes from the page
- **Impact.** users, answers, data, budget spent
- **Factors.** conditions, each with evidence

- **Actions.** owned, dated, checked
- **Tests.** the cases, in the release gate

#### [day3#check-factor] Which line belongs in the review?

*Checkpoint*

**Question:** Four draft lines for INC-0731's contributing factors. Which one belongs in a blameless review?

- A. The release engineer should have checked Arabic before shipping
- B. Human error during the template change
- C. Arabic customers received wrong answers
- D. The release pipeline had no gate on Arabic answer quality

#### [day3#lab-3-4] Blameless review and regression test

Lab 3.4 · 25 min

Write a blameless review of a supplied incident and turn its failing cases into a regression test that fails on the bad version and passes on the fixed one.

[Open in Colab](https://colab.research.google.com/github/SDAIAAcademy/ae-403/blob/main/labs/D3_4_blameless_review.ipynb)

- [ ] Read the incident record (4 min)
- [ ] Timeline and contributing factors (7 min)
- [ ] Owned corrective actions (5 min)
- [ ] The regression test: fails before, passes after (9 min)
- [ ] ✱ Stretch: Add the test to the release gate as a step that runs before any canary

#### [day3#wrap-up] Three things to keep

*Day 3 · wrap-up*

- **Alert per slice.** Quality alerts per language, with windows short enough for step changes.
- **Mitigate, then diagnose.** Roles, a decision log, and the breach procedure from awareness.
- **Budgets decide releases.** A logged gate reads the remaining budget; every incident leaves a test behind.

#### [day3#next] Day 4: integrity and readiness

*Next*

- Where model files come from, how to prove they were not changed, and how to admit only verified models
- The last session starts the capstone: you judge whether another team's service is ready to launch

## Day 4: Integrity and readiness

Model provenance, signatures, bills of materials and production readiness reviews

#### [day4#title] Integrity and readiness

*SDAIA Academy · Reliability Engineering for AI Services*

Day 4: Model provenance, signatures, bills of materials and production readiness reviews

AI Engineering Track · 4 teaching days + capstone day · 4 sessions · 4 labs · AE-403

#### [day4#agenda] Integrity and readiness

*Today*

- **Session 1 · The model supply chain**: A model is files from somewhere; provenance and a hash for every file say which ones
- **Session 2 · Signing and verification**: A signed manifest of hashes binds every file to a signer; verification fails on any change
- **Session 3 · Bills of materials and admission**: A machine learning bill of materials and an admission policy reject unsigned or unlicensed models
- **Session 4 · Production readiness reviews**: A readiness review ranks findings by risk and sets launch conditions the owner can meet

#### [day4#review-day3] Which action closes INC-0731's biggest gap?

*Review of Day 3*

**Question:** INC-0731's review lists five contributing factors. Which corrective action blocks v2.4, and the next regression with another cause, before it reaches all Arabic users?

- A. Remind release engineers to test Arabic carefully
- B. Shorten the alert's long window to 30 minutes
- C. Fix the digit normalisation in the prompt template
- D. Route every model release through a canary with a per-language quality gate

### Session 1: The model supply chain

#### [day4#s1] The model supply chain

*Session 1*

- Trace a model artefact to its source and revision
- Hash every file and compare with the publisher's list
- Name where tampering hides in a model folder

Course map: Day 4 of 4, session 1 of 4

#### [day4#model-is-files] A model is a folder of files from somewhere

*From publisher to engine*

1. **Publisher** trains and releases
2. **Hub or mirror** stores and serves copies
3. **Your registry** what the pipeline pulls
4. **Engine** loads it for users

A file can be swapped at each hop: the weights, the configuration, even the licence.

#### [day4#what-can-change] Every file in the folder can change behaviour

*Inside the folder*

- **Weights.** One changed shard (a part of the weights) plants a behaviour that only some inputs trigger.
- **Tokenizer and config.** The tokenizer cuts text into tokens. A changed vocabulary or setting silently changes every answer.
- **Loadable code.** Pickled formats (saved Python objects) can run code when loaded; safetensors stores numbers only.

#### [day4#hash-explained] A hash is a fingerprint of a file's bytes

*A fingerprint*

- **Same bytes, same hash.** On any computer: two parties can compare files without sending them.
- **One byte changed.** A completely different hash, with no pattern that shows where the change is.
- **One way only.** Nobody can rebuild the file from its hash, or in practice make another file with the same hash.

SHA-256, the method used here, gives 64 characters per file. A hash is also called a digest.

#### [day4#provenance-record] Provenance is the record of where a file came from

*Three candidate fallback models*

| Artefact | Publisher | Obtained from | Licence |
| --- | --- | --- | --- |
| `assistant-small-v1` | the operator's ML platform team | the publisher | Apache-2.0 |
| `assistant-small-v1-mirror` | the operator's ML platform team | a third-party mirror | Apache-2.0 |
| `assistant-tiny-q4` | an external research group | the publisher | research use only |

#### [day4#hash-finding] Do the files match the publisher's list?

*Every file of the three, hashed*

```
# file: Lab 4.1 finding
artefact   assistant-small-v1-mirror
file       model-00002-of-00002.safetensors
expected   be1f25b1cc7b4c31...
found      eff1f6fb22ae544a...
decision   do not admit; obtain from the publisher and verify its signature
```

64 bytes of 24,576 differ. A hash proves the bytes differ, not who changed them or why.

#### [day4#pin-revision] A colleague pulls this model next year. Do the same files arrive?

*One model, asked for twice*

- Not by name: a name or a branch such as "main" can point to different files tomorrow
- Pin the model: record its source, its exact revision and every file's hash
- The pipeline downloads that revision only; a new revision needs a new review

#### [day4#verify-at-load] Check the bytes at every hop, not only at download

*Where to check*

- At download: hashes against the publisher's list, as in Lab 4.1
- At admission: the release gate of Session 3
- At load: the serving start-up checks the folder before the engine reads it

A copy changed between two hops fails at the next check.

#### [day4#hash-list-limit] The list sits beside the files on the mirror. Does it help?

*Files and their list*

- No: whoever can change a shard on a mirror can change the list beside it
- The publisher must sign the list
- The key to check it must reach you another way, not from the mirror
- Then a change to any file, or to the list, fails verification

#### [day4#check-hash] The hashes match; is the model safe to admit?

*Checkpoint*

**Question:** Every file of a downloaded model matches the hash list published on the same mirror. What can you conclude?

- A. The files are the publisher's originals
- B. The files match that list, and nothing more until the list is verified
- C. The model may be used commercially
- D. The model will answer as well as the original

#### [day4#lab-4-1] Provenance and the tampered file

Lab 4.1 · 25 min

Trace the provenance of three model artefacts and find the tampered file by its hash.

[Open in Colab](https://colab.research.google.com/github/SDAIAAcademy/ae-403/blob/main/labs/D4_1_provenance.ipynb)

- [ ] Read the three provenance records (5 min)
- [ ] Hash every file of each artefact (6 min)
- [ ] Compare with the publisher's list (7 min)
- [ ] Write the finding for the release engineer (7 min)
- [ ] ✱ Stretch: Find which file types can run code when loaded

### Session 2: Signing and verification

#### [day4#s2] Signing and verification

*Session 2*

- Sign a model folder as a manifest of hashed files
- Verify the signature at admission
- Explain what a signature proves and what it does not

Course map: Day 4 of 4, session 2 of 4

#### [day4#signed-manifest] A signature on one list covers every file in the folder

*Model signing*

1. **Hash** every file in the folder
2. **List** the manifest: each file and its digest
3. **Sign** the list, with the publisher's private key
4. **Bundle** list and signature, in one file beside the model

Anyone with the matching public key can check the list, and nobody without the private key can make a new one.

#### [day4#signing-terms] Each name is one layer around the list of hashes

*Four names on the signing path*

| Name | What it is |
| --- | --- |
| in-toto statement | a standard record that names the files and their digests |
| DSSE (Dead Simple Signing Envelope) | the wrapper that carries the statement and its signature |
| Sigstore bundle | one file with the envelope and what a verifier needs to check it |
| OpenSSF Model Signing | the library and format that sign a whole model folder this way |

#### [day4#key-or-keyless] Sign with a key you guard, or keylessly with an identity

*Two ways to sign*

- **A key.** A private and a public key. Verification needs the public key from a trusted channel. The lab uses this: no account, no network.
- **Keyless (Sigstore).** A short-lived certificate for a sign-in identity, recorded in a public log. Verification names the identity and its provider.

#### [day4#sign-code] Two lines sign; two lines verify

*In code*

```
# file: Lab 4.2
model_signing.signing.Config().use_elliptic_key_signer(
    private_key="key.priv").sign(model, "model.sig")

model_signing.verifying.Config().use_elliptic_key_verifier(
    public_key="key.pub").verify(model, "model.sig")   # raises on failure
```

#### [day4#verify-results] What does the verifier say?

*Three checks*

| Check | Result |
| --- | --- |
| signed folder, signer's public key | verified |
| `tokenizer.json` with one number changed | signature mismatch: hash mismatch for tokenizer.json |
| original folder, a different public key | key mismatch |

#### [day4#key-custody] Guard the release key like access to production

*The release key*

- The private key lives in a hardware module or the cloud's key service, never in a repository
- Only the release pipeline can sign with it; nobody can export it
- Every signature is logged: which folder, which pipeline run, and when

#### [day4#key-rotation] Plan for a leaked key before one leaks

*Losing a key*

- The pipeline trusts a short list of public keys, each with a start and an end date
- Rotate on a schedule: new releases are signed with a new key
- If a key leaks, remove it from the list at once
- Then re-sign every model still in service, after checking its files against their recorded hashes

#### [day4#what-signature-proves] The signature is valid. What has been proved?

*Limits*

- **Proved:** every file is what the key holder signed
- **Not proved:** that the model is good, safe or free of planted behaviour
- **Not proved:** that you may use it: licences are a separate rule

- **Where the key comes from.** The pipeline holds the trusted public key. A key shipped beside the model can be replaced with the model.

#### [day4#check-signature] The signature verifies

*Checkpoint*

**Question:** A model folder and its signature bundle both came from a partner's file share, along with the public key to check them. The signature verifies. What has been shown?

- A. The partner released these exact files
- B. The model contains no planted behaviour
- C. Only that the files match whoever holds that key, which could be anyone with access to the share
- D. The postal operator may deploy it in production

#### [day4#lab-4-2] Sign and verify a model folder

Lab 4.2 · 25 min

Sign a manifest of model files with a key, verify it, and show that a changed file fails verification.

[Open in Colab](https://colab.research.google.com/github/SDAIAAcademy/ae-403/blob/main/labs/D4_2_signing.ipynb)

- [ ] Generate a key pair (3 min)
- [ ] Sign the model folder (6 min)
- [ ] Read the signed statement (5 min)
- [ ] Verify, change one file, verify again (7 min)
- [ ] Verify against the wrong key (4 min)
- [ ] ✱ Stretch: Sign only the files the engine loads and say what that leaves out

### Session 3: Bills of materials and admission

#### [day4#s3] Bills of materials and admission

*Session 3*

- Write a CycloneDX ML-BOM for a model
- Write an admission policy with logged reasons
- Run the gate on valid, tampered and unlicensed artefacts

Course map: Day 4 of 4, session 3 of 4

#### [day4#ml-bom] A bill of materials (BOM) says what the release contains

*What is inside?*

```
# file: assistant-small-v1.cdx.json (Lab 4.3)
"components": [{
  "type": "machine-learning-model", "name": "assistant-small-v1",
  "publisher": "the operator's ML platform team",
  "licenses": [{"license": {"id": "Apache-2.0"}}],
  "modelCard": {"modelParameters": {"task": "text-generation"}},
  "components": [{"type": "file", "name": "model-00001-of-00002.safetensors",
                  "hashes": [{"alg": "SHA-256", "content": "750bb039..."}]}]
}]
```

The format is CycloneDX, an open standard; its machine learning profile (ML-BOM) adds the model card.

Each file hash in the BOM must equal the digest in the signed manifest.

#### [day4#admission-rules] The admission gate has four rules, and all must pass

*Who may enter production*

1. The signature verifies with the release key the pipeline holds
2. The bill of materials validates, and its hashes equal the signed digests
3. The licence is on the allow list: the licences your organisation accepts (here Apache-2.0, MIT)
4. No file format that runs code when loaded

#### [day4#licence-gate] A licence is a rule the gate checks, not a note in a document

*Licences*

- A research-only licence forbids use in a production service, however good the model is
- Apache-2.0 and MIT allow commercial use with notice; other model licences limit the use or the users
- Legal decides the allow list once; the gate reads the licence from the bill of materials on every release

A licence breach found after launch means withdrawing the model, not fixing it.

#### [day4#gate-run] Which rule stops which candidate?

*The pipeline run*

| Artefact | Signature | Bill of materials | Licence | Decision |
| --- | --- | --- | --- | --- |
| assistant-small-v1 | verified | matches | Apache-2.0 | admit |
| assistant-small-v1-mirror | mismatch | shard 2 differs | Apache-2.0 | reject |
| assistant-tiny-q4 | verified | matches | research only | reject |

#### [day4#cluster-admission] The cluster refuses any pod the gate did not admit

*In the cluster*

```
# file: release/kyverno-model-admission.yaml
kind: ValidatingPolicy
spec:
  validationActions: [Deny]
  validations:
  - expression: >-
      has(object.metadata.annotations) &&
      "models.example/signature" in object.metadata.annotations &&
      object.metadata.annotations["models.example/signature"] == "verified"
  # the same form for the bill of materials and the licence
```

#### [day4#bom-with-release] Keep the bill of materials with the release record

*Keeping the records*

- Store the BOM, the signature bundle and the gate log under the release's version
- An incident review can then say which files were serving at each minute
- When a component turns out faulty, or its licence changes, search the BOMs for every release that uses it

#### [day4#gate-fails-closed] The verifier crashes during a release. Admit or reject?

*When the gate breaks*

- Reject, with that reason: the gate fails closed, so no verdict means no admission
- An emergency override needs two roles to approve, and is logged and reviewed
- Start in audit mode: log what the gate would refuse for a week, then enforce

#### [day4#classification-note] The model's records are classified data too

*Data governance*

- Admission logs and bills of materials name suppliers, versions and keys: classify them before sharing
- Telemetry with answers can hold personal data: it inherits the answers' classification
- Where the release key and the model store live is a cloud control to review

#### [day4#check-admission] Which artefact does the gate admit?

*Checkpoint*

**Question:** Four candidate models for the fallback mode. The postal operator's allow list is Apache-2.0 and MIT. Which one passes all four rules?

- A. Apache-2.0, signature mismatch on one shard
- B. Research-only licence, signature verified
- C. MIT, signature verified, safetensors files, BOM hashes match
- D. Apache-2.0, signature verified, weights in a pickled .bin file

#### [day4#lab-4-3] Bill of materials and admission gate

Lab 4.3 · 25 min

Write a bill of materials for the valid artefact and a policy that rejects unsigned, tampered or unlicensed models, then run the gate on all three with logs.

[Open in Colab](https://colab.research.google.com/github/SDAIAAcademy/ae-403/blob/main/labs/D4_3_bom_admission.ipynb)

- [ ] Write the ML-BOM and validate it (8 min)
- [ ] Write the admission rules (7 min)
- [ ] Run the gate on the three artefacts (6 min)
- [ ] Read the logs as the auditor would (4 min)
- [ ] ✱ Stretch: Map each rule to the supplied Kyverno policy

### Session 4: Production readiness reviews

#### [day4#s4] Production readiness reviews

*Session 4*

- Apply a readiness checklist to another team's evidence
- Rank findings by likelihood and impact
- Set a launch decision with dated conditions

Course map: Day 4 of 4, session 4 of 4

#### [day4#readiness-review] A readiness review decides whether another team's service may launch

*Before launch*

- **Evidence.** Measured results, not claims: curves, logs, replays, drills.
- **Ranking.** Findings ordered by risk to users and to the organisation.
- **Decision.** Launch, launch with dated conditions, or not yet, and what would change it.

#### [day4#checklist-areas] Thirteen items in six areas: this week, as questions

*The checklist*

| Area | The question |
| --- | --- |
| Objectives | Per language, with burn-rate alerts? |
| Capacity | Load-tested to the busiest hour, with admission limits and a lost zone survived? |
| Degradation | Modes tested under faults, and disclosed? |
| Incidents | Roles, a decision log, the breach procedure? |
| Release | Releases decided on the remaining budget; a canary with a quality gate; a tested rollback? |
| Integrity | A verified signature and a bill of materials? |

#### [day4#read-the-claim] How would you mark this claim?

*Delivery-estimate assistant*

**Delivery-estimate team:** Objectives for availability and first-token time: **met**. 95% under 2 s to first token.

**Reviewer:** The postal operator's standard is 1.5 s. Partial.

Read every claim: "met" is the team's word, not the review's.

#### [day4#risk-arithmetic] Risk = likelihood × impact × gap

*Scoring findings*

| Finding | Likelihood | Impact | Gap | Risk |
| --- | --- | --- | --- | --- |
| Load test only at the average hour | 4 | 4 | 1 (missing) | 16 |
| Quality objective on English only | 4 | 5 | 0.5 (partial) | 10 |

Likelihood and impact run from 1 to 5; the gap is 1 when missing, 0.5 when partial, 0 when met.

> **The rule.** A missing item with impact 5 blocks the launch; any other with risk 8 or more becomes a dated condition.

#### [day4#ranked-findings] Which finding decides the launch?

*The five largest, ranked*

| Finding | Status | Impact | Risk |
| --- | --- | --- | --- |
| Load test only at the average hour (2.1 a second; the busiest was 6.4) | missing | 4 | 16 |
| Weights from a third-party mirror, unsigned | missing | 5 | 15 |
| Quality objective on English samples only | partial | 5 | 10 |
| Runbook (the on-call instructions) without roles or a decision log | missing | 3 | 9 |
| Quality alert on a daily average | partial | 4 | 8 |

The unsigned weights: the only missing item with impact 5, although not the highest score.

#### [day4#launch-decision] Not yet: an unsigned model blocks the launch

*The decision*

- **Blocking.** The model signature. Nobody can show the weights are the publisher's, and Lab 4.1 found a tampered mirror.
- **Launch conditions.** Busiest-hour load test and per-language quality within 14 days; runbook and quality alerts within 30, each with its proof.

#### [day4#capstone-kickoff] Your capstone is this review, on a real or supplied service, with measured evidence

*The capstone*

- A peer's service, or the supplied release pack for version 2.7 of the parcel assistant (`labs/capstone/`)
- Objectives, capacity, degradation, an incident drill, release integrity, a decision
- A public GitHub repository; a 10-minute defence with 5 minutes of panel questions
- During the questions, the panel injects a fault and you diagnose it live

#### [day4#check-launch] Which launch decision?

*Checkpoint*

**Question:** A service has every item met except two partial ones: its canary gates on latency only, and its fallback was never tested under a provider failure. Both have likelihood 4 and impact 4, so each scores a risk of 8. What do you decide under the postal operator's rule?

- A. Do not launch until both are fixed
- B. Launch with two dated conditions, each with the evidence that proves it
- C. Launch without conditions
- D. Ask the team to rerun their own checklist

#### [day4#lab-4-4] Readiness review of the delivery-estimate assistant

Lab 4.4 · 25 min

Apply the readiness checklist to the cross-border team's delivery-estimate assistant and rank the findings by risk.

[Open in Colab](https://colab.research.google.com/github/SDAIAAcademy/ae-403/blob/main/labs/D4_4_readiness_review.ipynb)

- [ ] Read the checklist and the evidence pack (5 min)
- [ ] Score each item from the evidence (7 min)
- [ ] Rank the findings by risk (6 min)
- [ ] Launch decision and conditions (7 min)
- [ ] ✱ Stretch: Choose the capstone service and the first three items you will test

#### [day4#wrap-up] Three things to keep

*Day 4 · wrap-up*

- **Hash what you received.** Against a list you can trust.
- **Verify before admission.** Signature, bill of materials, licence, format: all logged.
- **Review by risk.** Evidence over claims; a decision with dated, provable conditions.

#### [day4#next] Capstone day: the readiness review before the panel

*Next*

- Bring your repository, its logs and a running service (or the simulator) for the live fault
- Ten minutes of review, then five of questions with the live fault

## Capstone: Readiness review defences

A production readiness review defended before a panel, with a live fault to diagnose

#### [capstone#title] Readiness review defences

*SDAIA Academy · Reliability Engineering for AI Services*

Capstone: A production readiness review defended before a panel, with a live fault to diagnose

AI Engineering Track · 4 teaching days + capstone day · 10 min talk and demo · 5 min Q&A · AE-403

#### [capstone#agenda] How the day runs

*Capstone*

- **Expectations and final prep**: the rubric, the live fault, a last rehearsal
- **Defences**: ten minutes of review, five of questions with a live fault
- **Review and closing**: peer feedback, the trainer's review, the follow-up task

#### [capstone#deliverable] A readiness review of a real or supplied service, with measured evidence

*The capstone*

- A public GitHub repository: the review, the code and notebooks behind every number, the logs
- Load-test, chaos and pipeline logs, the drill's decision log, and a commit history that shows the work
- Findings ranked by risk, a launch decision, and dated conditions that each name their proof
- Synthetic data only: no personal data, no keys, no private model weights

- **Brief and template.** `labs/capstone/README.md` and `TEMPLATE_README.md`. The supplied service is version 2.7 of the case organisation's parcel assistant (`assistant_v27_pack.json`), running on the course's simulator.

#### [capstone#rubric] The rubric

*How reviews are scored*

| Item | Value |
| --- | --- |
| Objectives and alerts | 20% |
| Capacity and degradation | 25% |
| Incident drill and review | 20% |
| Release integrity | 15% |
| Readiness decision | 20% |

> **Every claim carries a number and the log it came from.** "Met" is the team's word; a review shows the measurement.

#### [capstone#format] Ten minutes of review, then five of questions with a live fault

*Format*

- **1 · The service.** What it does, for whom, its objectives. Two minutes.
- **2 · The evidence.** Capacity, degradation, the drill, the release gate: measured. Five minutes.
- **3 · The decision.** The top three findings, the decision, the conditions. Three minutes.

> **Peer feedback.** After each defence, everyone writes one strength, one question and one suggestion.

#### [capstone#live-fault] The panel injects a fault; you diagnose it aloud

*In the questions*

1. **1 · Inject** the assessor starts one fault, unannounced
2. **2 · Detect** which indicator moved, and which alert fires
3. **3 · Mitigate** the first action, and why before the root cause
4. **4 · Explain** what your review predicted, and what it missed

> **The reasoning is scored, not the speed.** Say what you look at first and why; a wrong first guess that you correct from the data is a good answer.

#### [capstone#week-recap] The week in four questions

*What the panel will look for*

- **What does good mean?** Indicators per language, budgets that change releases.
- **What survives the busiest hour?** Replicas that survive a lost zone, shedding by priority, honest degraded modes.
- **Who acts when it breaks?** Roles, a decision log, a review without blame, releases decided on the budget.
- **What are we running?** Hashes, signatures, a bill of materials, a ranked launch decision.

#### [capstone#running-order] Who defends when

*Running order*

| # | Presenter | Service reviewed |
| --- | --- | --- |
| 1 |  |  |
| 2 |  |  |
| 3 |  |  |
| 4 |  |  |
| 5 |  |  |
| 6 |  |  |
| 7 |  |  |
| 8 |  |  |

#### [capstone#final-prep] Final prep · 20 minutes

*Before the first defence*

Rehearse once, record a backup, open your service or the simulator on this screen.

#### [capstone#now-presenting] Now presenting

*Now defending*

#### [capstone#review] What the reviews showed

*Trainer review*

- **Strongest patterns.** What several reviews got right.
- **Common gaps.** What most reviews would fix next.
- **One surprise.** Something the live faults showed.

#### [capstone#what-next] Keep going

*After the course*

- **The follow-up task:** within 30 days, apply one standard from the course to a service in your team or an open-source deployment, and send the evidence
- **Your review stays yours:** keep it reproducible and act on the first condition you named today
- **The AI Engineering badge:** this course helps you prepare for the badge's Expert level

#### [capstone#thanks] Thank you

*SDAIA Academy*

Reliability Engineering for AI Services
