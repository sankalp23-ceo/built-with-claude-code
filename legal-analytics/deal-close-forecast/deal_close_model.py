# Author: Sankalp Dharana (github.com/sankalp23-ceo). Built with Claude Code, 2026. MIT licence.
"""When does the deal close? A Monte Carlo forecast for an example (fictional) deal.

Example deal: a private equity fund buys 60% of an unlisted Indian company.
Day 0 = signing. The deal closes a few days after the LAST approval comes in.

Steps that run side by side after signing:
  1. Prepare and file the CCI notice, then wait for CCI's decision.
     CCI time comes from real data: every ordinary Form I filing made
     Jan 2023 - Jun 2026 that ended in approval (cci_combinations_2011-2026.csv).
     Some notices are found invalid and must be refiled; that rate also comes from the data.
  2. Third-party consents (lenders, key contracts).          -> estimate
  3. (Scenario B only) Press Note 3 government approval,
     needed if an investor in the fund is from a country
     sharing a land border with India.                       -> estimate, no public data
Then 5-10 days of completion paperwork.

The steps are linked: a deal that is messy in one place tends to be messy in others.
This is a shared "deal friction" factor (correlation 0.3).

Inputs marked ESTIMATE are judgement, not data. Not tested against real closings.
Run:  python3 deal_close_model.py
"""
import csv, os, numpy as np
from datetime import datetime
from math import erf, sqrt, log

HERE = os.path.dirname(os.path.abspath(__file__))
N, SEED, RHO = 200_000, 7, 0.3
rng = np.random.default_rng(SEED)
Phi = lambda z: 0.5 * (1 + np.vectorize(erf)(z / sqrt(2)))

# ---- CCI data -------------------------------------------------------------
def d(s): return datetime.strptime(s, "%d/%m/%Y") if s else None
rows = list(csv.DictReader(open(os.path.join(HERE, "..", "cci-combinations-dataset", "cci_combinations_2011-2026.csv"))))
win = [r for r in rows if r["form"] == "I" and "Green" not in r["route"]
       and r["filed"] and datetime(2023, 1, 1) <= d(r["filed"]) <= datetime(2026, 6, 30)]
ok = [r for r in win if r["status"] in ("Approved", "Approved with modification", "No AAEC") and r["decided"]]
cci_days = np.array(sorted((d(r["decided"]) - d(r["filed"])).days for r in ok))
cci_days = cci_days[cci_days >= 0]
invalid_rate = sum(r["status"] == "Notice Not Valid" for r in win) / len(win)

# ---- helpers --------------------------------------------------------------
def lognorm_from(median, p90, z):
    s = (log(p90) - log(median)) / 1.2816
    return np.exp(log(median) + s * z)

def empirical(u, arr):                       # pick from real CCI times at quantile u
    idx = np.minimum((u * len(arr)).astype(int), len(arr) - 1)
    return arr[idx]

def run(press_note_3=False):
    shared = rng.standard_normal(N)
    z = lambda: sqrt(RHO) * shared + sqrt(1 - RHO) * rng.standard_normal(N)
    # 1. CCI: prepare + file (ESTIMATE 20-45 days, most likely 30), then decision (DATA)
    prep = rng.triangular(20, 30, 45, N)
    cci = empirical(Phi(z()), cci_days)
    bad = rng.random(N) < invalid_rate                  # invalid notice: refile ~30 days later, CCI again
    cci = cci + bad * (30 + empirical(rng.random(N), cci_days))
    t_cci = prep + cci
    # 2. third-party consents (ESTIMATE: median 35 days, 1 in 10 over 75)
    t_cons = lognorm_from(35, 75, z())
    steps = {"CCI": t_cci, "Consents": t_cons}
    # 3. Press Note 3 approval (ESTIMATE: median 120 days, 1 in 10 over 240)
    if press_note_3:
        steps["Press Note 3"] = lognorm_from(120, 240, z())
    last = np.max(np.vstack(list(steps.values())), axis=0)
    close = last + rng.uniform(5, 10, N)
    names = list(steps)
    driver = np.argmax(np.vstack(list(steps.values())), axis=0)
    return close, {n: (driver == i).mean() for i, n in enumerate(names)}, steps

def pct(a, q): return int(round(np.percentile(a, q)))

if __name__ == "__main__":
    print(f"CCI data: {len(ok)} ordinary Form I approvals filed Jan 2023-Jun 2026")
    print(f"  CCI decision: typical {pct(cci_days,50)} days, 1 in 4 over {pct(cci_days,75)}, "
          f"1 in 10 over {pct(cci_days,90)}; invalid-notice rate {invalid_rate:.1%}")
    gut = 30 + 30 + 7     # file in 30 days + CCI's 30-day first-look window + a week to complete
    for label, pn3 in (("A. No Press Note 3", False), ("B. With Press Note 3 approval", True)):
        close, drv, steps = run(pn3)
        print(f"\n{label}")
        print(f"  Closes: typical day {pct(close,50)}, 1 in 10 after day {pct(close,90)}")
        for day in (67, 90, 120, 150, 180, 240):
            print(f"  Closed by day {day:>3}: {np.mean(close <= day):5.0%}")
        print(f"  Long-stop date with a 90% chance of closing: day {pct(close,90)}")
        print("  Last approval to arrive: " + ", ".join(f"{k} {v:.0%}" for k, v in drv.items()))
        print(f"  Gut plan (day {gut}) is met in {np.mean(close <= gut):.0%} of runs")
