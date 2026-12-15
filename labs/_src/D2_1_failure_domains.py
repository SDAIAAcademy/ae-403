# %% [markdown]
# @header
#
# AI policy: AI-tutor. An assistant may explain the simulator or the arithmetic; the placement, the extra replicas and their cost are your decision.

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
import math
import pandas as pd

# %% [markdown]
# ## 1 · Read the capacity standard and the busiest hour
#
# The model platform team measured one replica with a load test, the method of AE-205: at 16
# requests in flight a replica serves 2.13 good requests a second (goodput: requests that meet
# both latency thresholds). They sized the fleet for the busiest hour with 25% headroom and placed
# it in two zones. A **zone** is a part of a data centre with its own power, cooling and network,
# so it can fail as one unit. Read their numbers; nothing to write yet.

# %%
std = U.load("capacity_standard")
traffic = U.load("traffic_hourly")
busiest = traffic.loc[traffic.rps.idxmax()]
BUSIEST_RPS = float(busiest.rps)
GOODPUT = std["goodput_rps_per_replica"]
today = std["replicas_today"]
need_all_up = math.ceil(BUSIEST_RPS * (1 + std["headroom_all_up"]) / GOODPUT)
print(f"busiest hour: day {int(busiest.day)}, hour {int(busiest.hour)}, {BUSIEST_RPS} requests a second")
print(f"typical daily peak: {traffic.groupby('day').rps.max().median():.2f} requests a second")
print(f"replicas for the busiest hour with 25% headroom: ceil({BUSIEST_RPS} x 1.25 / {GOODPUT}) = {need_all_up}")
print("placement today:", today, "· one replica-hour costs SAR", std["replica_hour_sar"])

# %% [markdown]
# ## 2 · Lose a zone and replay the busiest hour on the survivors
#
# ✏️ **Exercise** · For every zone of a placement, and for no loss at all, call
# `U.zone_loss(placement, zone, BUSIEST_RPS, seconds=SECONDS)`. It replays the busiest hour on the
# replicas that survive, each carrying an equal share. Return one row per case with: lost,
# survivors, per_replica_rps, P1_met (share of tracking requests within 1,500 ms) and P1_ttft_p95_ms.

# %%
SECONDS = U.pick(900, 300)


def loss_table(placement: dict, busiest_rps: float) -> pd.DataFrame:
    # BEGIN SOLUTION
    rows = []
    for zone in [None] + list(placement):
        r = U.zone_loss(placement, zone, busiest_rps, seconds=SECONDS)
        rows.append({"lost": zone or "none", "survivors": r["survivors"], "per_replica_rps": r["per_replica_rps"],
                     "P1_met": round(r["P1_met"], 3), "P1_ttft_p95_ms": r["P1_ttft_p95_ms"]})
    return pd.DataFrame(rows)
    # END SOLUTION

# %%
try:
    today_loss = loss_table(today, BUSIEST_RPS)
except NotImplementedError:
    today_loss = U.reference("lab_2_1_today_loss")
U.keep("lab_2_1_today_loss", today_loss)
print(today_loss.to_string(index=False))
worst = today_loss.set_index("lost").loc["zone-a"]
U.ok(worst.P1_met < 0.5, f"losing zone-a leaves {worst.survivors} replicas at {worst.per_replica_rps} requests a second each: the objective is lost")

# %% [markdown]
# **Look at** the row for zone-a. The fleet has 39% headroom with every zone up, and it still
# fails: headroom measured on the whole fleet says nothing about the largest piece you can lose.
#
# ## 3 · Size the fleet for the loss of one zone
#
# ✏️ **Exercise** · The new standard of the national postal and parcels operator (the case organisation): after losing its largest zone, the fleet still carries
# the busiest hour at no more than the goodput of the operating point, and with every zone up the
# busiest hour uses at most 80% of goodput. For 2, 3 and 4 zones of equal size, return the
# replicas per zone, the total, the load share with every zone up and after a loss, and the
# monthly cost (720 hours a month).

# %%
def size_for_zone_loss(busiest_rps: float, goodput: float, zones: int, sar_per_hour: float) -> dict:
    # BEGIN SOLUTION
    survivors_needed = math.ceil(busiest_rps / goodput)
    per_zone = max(math.ceil(survivors_needed / (zones - 1)),
                   math.ceil(math.ceil(busiest_rps * 1.25 / goodput) / zones))
    total = per_zone * zones
    return {"zones": zones, "per_zone": per_zone, "total": total,
            "load_all_up": round(busiest_rps / (total * goodput), 3),
            "load_after_loss": round(busiest_rps / ((total - per_zone) * goodput), 3),
            "sar_per_month": int(total * sar_per_hour * 720)}
    # END SOLUTION

# %%
try:
    designs = pd.DataFrame([size_for_zone_loss(BUSIEST_RPS, GOODPUT, z, std["replica_hour_sar"]) for z in (2, 3, 4)])
except NotImplementedError:
    designs = U.reference("lab_2_1_designs")
U.keep("lab_2_1_designs", designs)
print(designs.to_string(index=False))
best = designs.sort_values("total").iloc[0]
U.ok(int(best.total) == 6 and int(best.zones) == 3, f"{int(best.zones)} zones of {int(best.per_zone)}: {int(best.total)} replicas survive the loss of any zone")
spread = {f"zone-{c}": int(best.per_zone) for c in "abc"[: int(best.zones)]}
check = U.zone_loss(spread, "zone-a", BUSIEST_RPS, seconds=SECONDS)
print("new placement", spread, "after losing zone-a:", check)

# %% [markdown]
# **Look at** the replay of the new placement after a loss: 1.91 requests a second per replica is
# below the goodput of 2.13, yet only about 94% of tracking requests meet 1,500 ms, just under the
# 95% objective. Goodput was measured with a steady 16 requests in flight; real arrivals come in
# bursts. During a loss the survivors sit at the knee, and the admission and shedding of Session 2
# must keep the tracking objective there (Lab 2.4 tests it). The other choice is a third replica
# per zone: SAR 97,200 more a month.
#
# ## 4 · Find the failure domain that every replica shares
#
# Spreading the replicas is not enough if they all need one part that lives in a single zone.
# ✏️ **Exercise** · From `dependencies.csv`, return the parts that run in only one zone, with the
# zone, what needs them and what happens if they are lost.

# %%
deps = U.load("dependencies")


def single_zone_parts(deps: pd.DataFrame) -> pd.DataFrame:
    # BEGIN SOLUTION
    one = deps[deps.zones.str.split().str.len() == 1].copy()
    return one[["part", "zones", "needed_for", "if_lost", "owner"]].reset_index(drop=True)
    # END SOLUTION

# %%
try:
    hidden = single_zone_parts(deps)
except NotImplementedError:
    hidden = U.reference("lab_2_1_hidden")
U.keep("lab_2_1_hidden", hidden)
print(hidden.to_string(index=False))
U.ok(set(hidden.part) == {"retrieval index", "tracking database primary", "quality grading queue"},
     "three parts live in one zone: each is a failure domain the replicas share")

# %% [markdown]
# **Look at** the retrieval index in zone-a. With replicas in three zones, losing zone-a still
# takes help answers down to the cache. The capacity standard gains one line: every part on the
# request path runs in at least two zones, or has a degraded mode that is tested.
#
# ✱ **Stretch** · Price the placement of three replicas per zone (no shedding during a loss)
# against two per zone, and write the one-line decision you would put to the service owner.

# %% [markdown]
# ## Check yourself
#
# 1. The fleet has 39% headroom with every zone up. Why can it still miss the objective?
#    <details><summary>Answer</summary>Headroom is measured on the whole fleet. Losing the zone with three of five replicas removes 60% of capacity at once, far more than 39%.</details>
# 2. Why do three zones of two replicas cost less than two zones of four?
#    <details><summary>Answer</summary>Each zone you can lose is a smaller share of the fleet: one zone of three is a third, one zone of two is a half, so fewer spare replicas cover the loss.</details>
# 3. Why is the retrieval index a failure domain even after the replicas are spread?
#    <details><summary>Answer</summary>Every help answer needs it and it runs in one zone, so losing that zone breaks help answers on every replica.</details>
#
# **Carry forward** · The operating point (16 in flight per replica) is the concurrency cap of Lab 2.2; Lab 2.4 loses a zone of the new placement.
