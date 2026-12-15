# %% [markdown]
# @header
#
# AI policy: AI-tutor. An assistant may explain the fault injector; the hypothesis, the minimum service and the abort condition are yours.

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
# ## 1 · Write the hypothesis and the minimum service
#
# `U.Service` is the parcel assistant's request path: gateway, retrieval, the model (with a fallback model),
# and the tracking API. Faults are switched on by name, the way Toxiproxy adds a toxic to a
# connection or Chaos Mesh injects a fault into a pod: `retrieval_outage`, `provider_timeout`.
# A lost zone is replayed with `U.zone_loss`, as in Lab 2.1.
#
# ✏️ **Exercise** · Write the experiment as data: a hypothesis that could be false, the minimum
# service as numbers, the blast radius (which traffic is exposed) and the abort condition.

# %%
def experiment() -> dict:
    # BEGIN SOLUTION
    return {
        "hypothesis": "With retrieval down, the model provider timing out or one zone lost, the parcel assistant still answers tracking questions and answers or plainly declines every help question",
        "minimum_service": {"tracking_answered": 0.95, "p95_latency_ms": 5000, "silent_failures": 0,
                            "tracking_within_objective": 0.95},
        "blast_radius": "the simulated service only; in production, one replica's share of traffic behind a flag",
        "abort_if": "tracking answered below 90% for one minute, or any personal data in a degraded answer",
    }
    # END SOLUTION

# %%
try:
    EXP = experiment()
except NotImplementedError:
    EXP = U.reference("lab_2_4_experiment")
U.keep("lab_2_4_experiment", EXP)
MIN = EXP["minimum_service"]
print(EXP["hypothesis"])
N = U.pick(4000, 1500)


def run(service, n=N, seed=0) -> pd.DataFrame:
    """n requests: 40% tracking, 60% help, 60% Arabic. One row per request."""
    rows = []
    for i in range(n):
        kind = "tracking" if service.rng.random() < 0.4 else "help"
        lang = "ar" if service.rng.random() < 0.6 else "en"
        mode, lat, ok = service.handle(kind, lang)
        # a help question the service cannot answer gets a plain "not now" message: declined, not silent
        declined = mode == "unanswered"
        rows.append({"kind": kind, "lang": lang, "mode": mode, "latency_ms": lat, "ok": ok, "declined": declined})
    return pd.DataFrame(rows)


def summary(df: pd.DataFrame) -> dict:
    t = df[df.kind == "tracking"]
    return {"tracking_answered": round(float(t.ok.mean()), 3),
            "help_answered": round(float(df[df.kind == "help"].ok.mean()), 3),
            "p95_latency_ms": round(float(df.latency_ms.quantile(0.95))),
            "silent_failures": int(((~df.ok) & (~df.declined)).sum()),
            "modes": df["mode"].value_counts().to_dict()}


print("steady state:", summary(run(U.Service())))

# %% [markdown]
# ## 2 · Retrieval outage: does the cached mode hold?
#
# ✏️ **Exercise** · Run the service with the `retrieval_outage` fault, once with the cache on and
# once with it off, and return both summaries.

# %%
def retrieval_outage():
    # BEGIN SOLUTION
    out = {}
    for cache in (True, False):
        s = U.Service(cache=cache)
        s.faults = {"retrieval_outage"}
        out["cache on" if cache else "cache off"] = summary(run(s))
    return out
    # END SOLUTION

# %%
try:
    r_out = retrieval_outage()
except NotImplementedError:
    r_out = U.reference("lab_2_4_retrieval")
U.keep("lab_2_4_retrieval", r_out)
for k, v in r_out.items():
    print(k, v)
U.ok(r_out["cache on"]["tracking_answered"] >= MIN["tracking_answered"] and r_out["cache on"]["silent_failures"] == 0,
     "with the cache on, tracking holds and every unanswered help question is declined plainly")
U.ok(r_out["cache off"]["silent_failures"] > 0, "with the cache off, help questions fail with errors")

# %% [markdown]
# ## 3 · Provider timeout: does the fallback take over?
#
# ✏️ **Exercise** · Inject `provider_timeout` with the fallback on, for client timeouts of 3, 6 and
# 10 seconds. Which timeout keeps the p95 latency within the minimum service?

# %%
def provider_timeout(timeouts=(3000, 6000, 10000)) -> pd.DataFrame:
    # BEGIN SOLUTION
    rows = []
    for t in timeouts:
        s = U.Service(timeout_ms=t)
        s.faults = {"provider_timeout"}
        rows.append({"timeout_ms": t, **{k: v for k, v in summary(run(s)).items() if k != "modes"}})
    return pd.DataFrame(rows)
    # END SOLUTION

# %%
try:
    p_out = provider_timeout()
except NotImplementedError:
    p_out = U.reference("lab_2_4_provider")
U.keep("lab_2_4_provider", p_out)
print(p_out.to_string(index=False))
good_t = p_out[p_out.p95_latency_ms <= MIN["p95_latency_ms"]].timeout_ms.tolist()
U.ok(good_t == [3000], "only the 3-second timeout hands over to the fallback fast enough")

# %% [markdown]
# ## 4 · Zone loss: does the minimum service hold on the survivors?
#
# Lab 2.1 moved the fleet from two zones (3 and 2 replicas) to three zones of 2, sized so that the
# survivors of a zone loss carry the busiest hour. Its replay without admission left tracking just
# under the objective. This experiment tests the design with the gateway of Lab 2.2 in front.
#
# ✏️ **Exercise** · Lose zone-a at the busiest hour three ways: today's placement with the
# gateway, the new placement without it, and the new placement with it. Return one row per case
# with survivors, per_replica_rps, P1_met, P2_met and P2_shed.

# %%
BUSIEST_RPS = float(U.load("traffic_hourly").rps.max())
TODAY = U.load("capacity_standard")["replicas_today"]
SPREAD = {"zone-a": 2, "zone-b": 2, "zone-c": 2}


def gateway_of_lab_2_2():
    return U.Gateway(cap=16, queue_limits={"P1": 20, "P2": 6, "P3": 4}, class_caps={"P3": 2}, deadline_s={"P2": 1.0})


def zone_loss_cases() -> pd.DataFrame:
    # BEGIN SOLUTION
    rows = []
    for name, placement, gw in [("today, gateway", TODAY, gateway_of_lab_2_2),
                                ("three zones, no gateway", SPREAD, None),
                                ("three zones, gateway", SPREAD, gateway_of_lab_2_2)]:
        r = U.zone_loss(placement, "zone-a", BUSIEST_RPS, gateway=gw, seconds=U.pick(900, 300))
        rows.append({"case": name, "survivors": r["survivors"], "per_replica_rps": r["per_replica_rps"],
                     "P1_met": round(r["P1_met"], 3), "P2_met": round(r["P2_met"], 3), "P2_shed": r["P2_shed"]})
    return pd.DataFrame(rows)
    # END SOLUTION

# %%
try:
    zl = zone_loss_cases()
except NotImplementedError:
    zl = U.reference("lab_2_4_zone_loss")
U.keep("lab_2_4_zone_loss", zl)
print(zl.to_string(index=False))
z = zl.set_index("case")
U.ok(z.loc["today, gateway", "P1_met"] < MIN["tracking_within_objective"],
     "today's placement misses the tracking objective after losing zone-a, even with shedding")
U.ok(z.loc["three zones, gateway", "P1_met"] >= MIN["tracking_within_objective"],
     "three zones with the gateway keep tracking within its objective; help questions pay by shedding")

# %% [markdown]
# **Look at** the last row: tracking keeps its objective because help questions are shed first.
# The experiment confirms the design of Lab 2.1 only together with the gateway of Lab 2.2. Zone-a
# also holds the retrieval index (Lab 2.1, step 4), so its loss is a retrieval outage too: the
# cached mode of step 2 answers about 65% of help questions and declines the rest plainly.
#
# ✱ **Stretch** · Lose zone-b instead: it holds the tracking database primary. Write the
# hypothesis, the minimum service and the abort condition for that experiment before you run anything.

# %% [markdown]
# ## Check yourself
#
# 1. What makes a chaos experiment different from breaking things?
#    <details><summary>Answer</summary>A written hypothesis that could be false, a measured minimum service, a limited blast radius and an abort condition decided before it starts.</details>
# 2. Why is a long client timeout worse during a provider failure?
#    <details><summary>Answer</summary>Every request waits the whole timeout before the fallback starts, so the fallback's answer arrives after users have given up.</details>
# 3. Why does the three-zone placement need the gateway during a zone loss?
#    <details><summary>Answer</summary>The survivors run at 1.91 requests a second each, at the knee. Bursts push tracking past 1,500 ms unless help questions are shed first.</details>
#
# **Carry forward** · The experiment record (`data/reference/lab_2_4_experiment.json`) is the template for the capstone's chaos evidence.
