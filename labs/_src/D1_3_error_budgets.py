# %% [markdown]
# @header
#
# AI policy: AI-tutor. An assistant may check your arithmetic; it does not set the objectives or the policy thresholds.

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
# ## 1 · Write the four objectives with their windows
#
# `telemetry_month.csv`: 30 days in five-minute slots, per language: `valid` requests, `ok`
# (served), `ttft_good` (first token within 1,500 ms), `graded` and `passed` answers.
#
# ✏️ **Exercise** · Write the parcel assistant's objectives as data: name, target, the indicator's good and valid
# columns, and the language slice when there is one. Use a rolling 30-day window for all four:
# availability 99.5%, first token within 1,500 ms for 95% of served requests, and answer quality
# 95% for each language separately.

# %%
def objectives() -> list[dict]:
    # BEGIN SOLUTION
    return [
        {"name": "availability", "target": 0.995, "good": "ok", "valid": "valid", "lang": None},
        {"name": "ttft", "target": 0.95, "good": "ttft_good", "valid": "ok", "lang": None},
        {"name": "quality_ar", "target": 0.95, "good": "passed", "valid": "graded", "lang": "ar"},
        {"name": "quality_en", "target": 0.95, "good": "passed", "valid": "graded", "lang": "en"},
    ]
    # END SOLUTION

# %%
try:
    OBJ = objectives()
except NotImplementedError:
    OBJ = U.reference("lab_1_3_objectives")
U.keep("lab_1_3_objectives", OBJ)
month = U.load("telemetry_month")
print(pd.DataFrame(OBJ))

# %% [markdown]
# ## 2 · Compute the budget and what the month burned
#
# The error budget is the share of valid events allowed to be bad: `1 - target`. ✏️ **Exercise** ·
# For each objective return the indicator over the month, the budget in events, the bad events
# and the share of the budget burned.

# %%
def budget(month: pd.DataFrame, o: dict) -> dict:
    # BEGIN SOLUTION
    x = month if o["lang"] is None else month[month.lang == o["lang"]]
    valid, good = int(x[o["valid"]].sum()), int(x[o["good"]].sum())
    allowed = (1 - o["target"]) * valid
    bad = valid - good
    return {"objective": o["name"], "indicator": round(good / valid, 5), "budget_events": round(allowed),
            "bad_events": bad, "burned": round(bad / allowed, 3), "remaining": round(1 - bad / allowed, 3)}
    # END SOLUTION

# %%
try:
    report = pd.DataFrame([budget(month, o) for o in OBJ])
except NotImplementedError:
    report = U.reference("lab_1_3_budget")
U.keep("lab_1_3_budget", report)
print(report)
U.ok(report.set_index("objective").loc["quality_ar", "remaining"] < 0.25, "Arabic quality has less than a quarter of its budget left")

# %% [markdown]
# ## 3 · Find the week that burned most and why
#
# ✏️ **Exercise** · Bad events per week (days 1 to 7 are week 1) for each objective. Then read
# `month` around the worst week to say what happened: an outage, slow evenings, a language drop.

# %%
def weekly_bad(month: pd.DataFrame, OBJ: list[dict]) -> pd.DataFrame:
    # BEGIN SOLUTION
    m = month.assign(week=(month.day - 1) // 7 + 1)
    out = {}
    for o in OBJ:
        x = m if o["lang"] is None else m[m.lang == o["lang"]]
        g = x.groupby("week")[[o["valid"], o["good"]]].sum()
        out[o["name"]] = g[o["valid"]] - g[o["good"]]
    return pd.DataFrame(out).reset_index()
    # END SOLUTION

# %%
try:
    weeks = weekly_bad(month, OBJ)
except NotImplementedError:
    weeks = U.reference("lab_1_3_weeks")
U.keep("lab_1_3_weeks", weeks)
print(weeks)
worst = weeks.set_index("week")[["ttft", "quality_ar"]].sum(axis=1).idxmax()
U.ok(worst == 3, f"week {worst} burned most first-token and Arabic quality budget")
d = month[(month.day.between(15, 21))].groupby("day")[["ok", "ttft_good"]].sum()
print("week 3, share within 1,500 ms by day:\n", (d.ttft_good / d.ok).round(3).to_dict())

# %% [markdown]
# ## 4 · Measure the normal burn of each budget
#
# A **normal burn rate** says how fast an ordinary day spends the budget: the bad share of a
# typical day divided by the budget share (1 minus the target). At 1.0 a month of ordinary days
# spends exactly the whole budget; at 0.5 it spends half and leaves half for incidents and changes.
#
# ✏️ **Exercise** · For each objective, compute the bad share of every day, take the median day,
# and return the normal bad share, the normal burn rate and the room left (1 minus the burn rate).

# %%
def normal_burn(month: pd.DataFrame, o: dict) -> dict:
    # BEGIN SOLUTION
    x = month if o["lang"] is None else month[month.lang == o["lang"]]
    daily = x.groupby("day")[[o["valid"], o["good"]]].sum()
    bad_share = float(((daily[o["valid"]] - daily[o["good"]]) / daily[o["valid"]]).median())
    burn = bad_share / (1 - o["target"])
    return {"objective": o["name"], "normal_bad_share": round(bad_share, 4), "normal_burn": round(burn, 2),
            "room_left": round(1 - burn, 2)}
    # END SOLUTION

# %%
try:
    normal = pd.DataFrame([normal_burn(month, o) for o in OBJ])
except NotImplementedError:
    normal = U.reference("lab_1_3_normal")
U.keep("lab_1_3_normal", normal)
print(normal.to_string(index=False))
tightest = normal.sort_values("normal_burn").iloc[-1]
U.ok(tightest.objective == "quality_ar" and tightest.normal_burn > 0.5,
     f"{tightest.objective}: ordinary days alone spend {tightest.normal_burn:.0%} of the budget")

# %% [markdown]
# **Look at** Arabic quality: before any incident or change, ordinary days spend more than half
# its budget. One bad release can spend most of the rest. That is why Day 3 alerts on this objective first,
# and why the release policy of Day 3 reads its remaining budget before every change.
#
# ✱ **Stretch** · Convert the availability budget into minutes of full outage: 0.5% of a 30-day
# month, at even traffic. Then say why the minutes are only a guide when traffic is not even.

# %% [markdown]
# ## Check yourself
#
# 1. The month's availability is 99.82% against 99.5%. How much of the budget is left?
#    <details><summary>Answer</summary>About 64%: 0.18% bad out of the 0.5% allowed is 36% burned.</details>
# 2. Why does a 95% quality objective leave little room when Arabic normally passes 97.1%?
#    <details><summary>Answer</summary>Normal operation already burns more than half the budget (2.9% of 5%); the one two-day drop of this month spent more than half of the rest.</details>
# 3. Arabic quality has a normal burn rate of about 0.58. What does that leave?
#    <details><summary>Answer</summary>Ordinary days spend about 58% of the month's budget, so about 42% is left for incidents and risky changes together.</details>
#
# **Carry forward** · The objectives and budgets are in `data/reference/lab_1_3_objectives.json` and `lab_1_3_budget.json`; Lab 3.1 alerts on the quality one and Lab 3.3 decides releases from the remaining budgets.
