---
course: "Reliability Engineering for AI Services"
code: "AE-403"
version: "2027.5.0"
deck: "day2"
day: 2
language: "en"
view: "trainee"
source: "https://sdaiaacademy.github.io/ae-403/slides/day2.html"
---

# Reliability Engineering for AI Services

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
