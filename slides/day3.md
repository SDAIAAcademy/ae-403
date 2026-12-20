---
course: "Reliability Engineering for AI Services"
code: "AE-403"
version: "2027.4.0"
deck: "day3"
day: 3
language: "en"
view: "trainee"
source: "https://sdaiaacademy.github.io/ae-403/slides/day3.html"
---

# Reliability Engineering for AI Services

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
