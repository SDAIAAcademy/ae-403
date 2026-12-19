# %% [markdown]
# @header
#
# AI policy: AI-tutor. An assistant may explain pandas or the rolling window; the thresholds, the exceptions and each release decision are yours to defend.

# %%
import os, sys, subprocess
from pathlib import Path

IN_COLAB = "google.colab" in sys.modules
if IN_COLAB:
    REPO_URL = "https://github.com/SDAIAAcademy/ae-403.git"
    if not Path("/content/ae-403").exists():
        subprocess.run(["git", "clone", "-q", REPO_URL, "/content/ae-403"], check=True)
    os.chdir("/content/ae-403/labs")
    subprocess.run([sys.executable, "-m", "pip", "install", "-q", "-r", "requirements-colab.txt"], check=True)
else:
    while not Path("_tools").exists() and Path.cwd() != Path.cwd().parent:
        os.chdir("..")  # solutions/ notebooks run from labs/
sys.path.insert(0, os.getcwd())
import relia as U
import pandas as pd

# %% [markdown]
# ## 1 · Read the policy and the quarter
#
# The error-budget policy of the national postal and parcels operator (the case organisation) decides each release from the **remaining budget**: the share of a
# 30-day budget not yet spent. Day 1 computed it for one month; here it rolls day by day.
#
# | Remaining budget of every objective the change touches | Decision |
# |---|---|
# | 50% or more | go |
# | 25% to 50% | go behind a canary: a small share of users gets the release first |
# | below 25% | freeze: only security and reliability fixes go |
#
# `quarter_budget.csv` has 120 days of valid and bad events per objective; days 1 to 30 are the
# month before the quarter. `quarter_requests.csv` has the eleven release requests of the
# quarter and `quarter_incidents.csv` the three incidents. Read them; nothing to write yet.

# %%
POLICY = {"go": 0.50, "canary": 0.25, "exempt": ("security", "reliability"), "window_days": 30, "review_share": 0.20}
q = U.load("quarter_budget")
reqs = U.load("quarter_requests").fillna("")
incidents = U.load("quarter_incidents")
print(reqs[["id", "day", "change", "change_class", "touches"]].to_string(index=False))
print(incidents[["id", "first_day", "objective", "cause_class", "owner", "owner_froze_releases"]].to_string(index=False))

# %% [markdown]
# ## 2 · Decide one request from its class and its budgets
#
# ✏️ **Exercise** · Write `decide(request, remaining)`. `remaining` maps each objective to its
# remaining share. A security or reliability fix goes whatever the budget. Any other change is
# charged to the objectives it touches: take the lowest remaining share among them and apply the
# table. Return the decision (`go`, `canary` or `freeze`) and a one-sentence reason.

# %%
def decide(request: dict, remaining: dict) -> tuple[str, str]:
    # BEGIN SOLUTION
    if request["change_class"] in POLICY["exempt"]:
        return "go", f"{request['change_class']} fixes go during a freeze"
    touched = request["touches"].split()
    name = min(touched, key=lambda t: remaining[t])
    low = remaining[name]
    if low >= POLICY["go"]:
        return "go", f"lowest remaining budget is {name} at {low:.0%}"
    if low >= POLICY["canary"]:
        return "canary", f"{name} has {low:.0%} left: release behind the canary gate"
    return "freeze", f"{name} has {low:.0%} left: only fixes until it is back above 25%"
    # END SOLUTION

# %%
day1 = U.reference("lab_1_3_budget")
day1_remaining = dict(zip(day1.objective, day1.remaining))
five = U.load("release_requests").rename(columns={"kind": "change_class"})
try:
    five_dec = [decide(r._asdict(), day1_remaining)[0] for r in five.itertuples()]
except NotImplementedError:
    five_dec = U.reference("lab_3_3_five")
U.keep("lab_3_3_five", five_dec)
print(dict(zip(five.id, five_dec)))
U.ok(five_dec == ["freeze", "go", "go", "go", "freeze"], "Day 1's month: the model update and the Arabic index refresh wait")

# %% [markdown]
# ## 3 · Roll the budget day by day: when does the freeze start and end?
#
# ✏️ **Exercise** · For every day of the quarter (31 to 120) and every objective, compute the
# remaining budget over the 30 days before that day: 1 minus bad events over allowed events, where
# allowed is (1 minus the target) times the valid events of the window. Return a frame with one
# row per day and one column per objective.

# %%
def rolling_remaining(q: pd.DataFrame, days=range(31, 121), window: int = 30) -> pd.DataFrame:
    # BEGIN SOLUTION
    rows = []
    for d in days:
        w = q[(q.day >= d - window) & (q.day <= d - 1)]
        g = w.groupby("objective").agg(valid=("valid", "sum"), bad=("bad", "sum"), target=("target", "first"))
        rem = 1 - g.bad / ((1 - g.target) * g.valid)
        rows.append({"day": d, **rem.round(3).to_dict()})
    return pd.DataFrame(rows)
    # END SOLUTION

# %%
try:
    rem = rolling_remaining(q)
except NotImplementedError:
    rem = U.reference("lab_3_3_remaining")
U.keep("lab_3_3_remaining", rem)
frozen = {o: rem[rem[o] < POLICY["canary"]].day.tolist() for o in ("availability", "ttft", "quality_ar", "quality_en")}
spans = {o: (d[0], d[-1]) for o, d in frozen.items() if d}
print("frozen days (first, last) per objective:", spans)
U.ok(spans.get("quality_ar") == (76, 104), "Arabic quality: frozen from day 76, thawed on day 105 when day 74 leaves the window")
U.ok(spans.get("availability") == (62, 91), "availability: frozen for the 30 days after the failover of day 61")

# %% [markdown]
# **Look at** the thaw: no one lifts the freeze. It ends when enough bad days leave the 30-day
# window: day 74 leaves on day 105 and the remaining budget is back above 25%. That is why a freeze
# after a large incident lasts about a month.
#
# ## 4 · Burn caused by a dependency
#
# INC-0802 was a failover of the tracking database, run by the tracking API team, which froze its
# own releases. The postal operator's policy follows the example policy of the Google SRE Workbook: such burn
# still counts against the objective (users felt it), but it does not freeze the parcel assistant's own changes.
#
# ✏️ **Exercise** · Return the remaining budget of one objective on one day, leaving out the bad
# events of incidents whose cause class is `dependency` and whose owner froze its releases.

# %%
def remaining_for_releases(q: pd.DataFrame, incidents: pd.DataFrame, day: int, objective: str, window: int = 30) -> float:
    # BEGIN SOLUTION
    excused = set(incidents[(incidents.cause_class == "dependency") & (incidents.owner_froze_releases == "yes")].id)
    w = q[(q.objective == objective) & (q.day >= day - window) & (q.day <= day - 1)]
    bad = w.bad.sum() - w[w.incident.isin(excused)].incident_bad.sum()
    return round(float(1 - bad / ((1 - w.target.iloc[0]) * w.valid.sum())), 3)
    # END SOLUTION

# %%
try:
    r03 = {"counted": float(rem.set_index("day").loc[63, "availability"]),
           "for_releases": remaining_for_releases(q, incidents, 63, "availability")}
except NotImplementedError:
    r03 = U.reference("lab_3_3_r03")
U.keep("lab_3_3_r03", r03)
print("availability on day 63:", r03)
U.ok(r03["counted"] < 0.25 <= POLICY["go"] <= r03["for_releases"],
     "the failover leaves 20% of the budget, but the parcel assistant's own changes are judged on the rest")

# %% [markdown]
# ## 5 · The gate as code: a decision and a reason for every request
#
# ✏️ **Exercise** · Run the gate over the quarter's requests: for each request, build `remaining`
# for its day with `remaining_for_releases`, call `decide`, and log id, day, decision and reason.
# Then list the incidents that spent more than 20% of a 30-day budget: each needs a blameless
# review with at least one action the team must do first.

# %%
def gate_log(reqs: pd.DataFrame) -> pd.DataFrame:
    # BEGIN SOLUTION
    rows = []
    for r in reqs.itertuples():
        remaining = {o: remaining_for_releases(q, incidents, r.day, o) for o in r.touches.split()}
        decision, reason = decide(r._asdict(), remaining)
        rows.append({"id": r.id, "day": r.day, "change_class": r.change_class, "decision": decision, "reason": reason})
    return pd.DataFrame(rows)
    # END SOLUTION


def needs_review(q: pd.DataFrame, incidents: pd.DataFrame) -> pd.DataFrame:
    # BEGIN SOLUTION
    rows = []
    for i in incidents.itertuples():
        w = q[(q.objective == i.objective) & (q.day >= i.last_day - 29) & (q.day <= i.last_day)]
        share = w[w.incident == i.id].incident_bad.sum() / ((1 - w.target.iloc[0]) * w.valid.sum())
        rows.append({"id": i.id, "objective": i.objective, "budget_share": round(float(share), 2),
                     "review_with_action": bool(share > POLICY["review_share"])})
    return pd.DataFrame(rows)
    # END SOLUTION

# %%
try:
    log = gate_log(reqs)
    reviews = needs_review(q, incidents)
except NotImplementedError:
    log, reviews = U.reference("lab_3_3_log"), U.reference("lab_3_3_reviews")
U.keep("lab_3_3_log", log)
U.keep("lab_3_3_reviews", reviews)
print(log.to_string(index=False))
print(reviews.to_string(index=False))
U.ok(list(log.decision) == ["go", "go", "go", "go", "canary", "freeze", "go", "go", "freeze", "go", "canary"]
     and log.reason.str.len().min() > 0, "eleven requests, eleven decisions, every one with its reason")
U.ok(set(reviews[reviews.review_with_action].id) == {"INC-0802", "INC-0815"}, "two incidents spent more than 20% of a budget")

# %% [markdown]
# **Look at** R-06, R-09 and R-11: the same model update, asked three times. It waits twice and
# goes behind a canary once the Arabic bad days have left the window. R-07, the fix for the
# incident, went out during the freeze: that is what the exception is for.
#
# ✱ **Stretch** · The product owner disputes the freeze of R-09 because the new model may fix
# Arabic answers. Write the escalation line of the policy: who decides, and what evidence
# (for example a canary result per language) would change the decision.

# %% [markdown]
# ## Check yourself
#
# 1. Why does a freeze end on its own about 30 days after a large incident?
#    <details><summary>Answer</summary>The remaining budget is computed over the 30 days before each day; once the bad days leave the window, the remaining budget rises above 25%.</details>
# 2. Why does the failover of day 61 not freeze the parcel assistant's own changes?
#    <details><summary>Answer</summary>Another team's service caused it and that team froze its own releases; the burn still counts against the objective, but the parcel assistant's changes are judged on the budget they can affect.</details>
# 3. Why may R-07 go while R-06 waits, on days when Arabic quality has 15% left?
#    <details><summary>Answer</summary>R-07 is a reliability fix for the incident that spent the budget; R-06 is a model change that can only add risk to the same objective.</details>
#
# **Carry forward** · The gate's log (`data/reference/lab_3_3_log.json`) is the release evidence for the readiness review of Day 4.
