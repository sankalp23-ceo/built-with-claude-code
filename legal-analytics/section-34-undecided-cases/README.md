# Section 34: the undecided cases

Published figures on challenges to arbitral awards count only petitions that have been
decided. Petitions that are still pending, or that end in withdrawal or settlement, drop out,
so a raw "set-aside rate" can be biased.

This folder models the whole pipeline from the published Delhi High Court totals:

| File | What it does |
|---|---|
| `cr.py` | Bayesian competing-risks model (piecewise-constant hazards by time band; NumPyro/NUTS) fitted to the published margins: outcome by filing cohort, and outcome by time to disposal. Saves the posterior to `cr.npz`. |
| `mc.py` | Simulations on top of that posterior: pooling across groups of cases, how many cases are needed to detect a real difference, and what settlement does to the observed rate. Reads `cr.npz`. |
| `robust.py` | Re-runs the pooling with a contaminated prior (a 10% chance that any group is an outlier) to check the conclusions do not depend on every group being ordinary. |
| `*.json`, `figures/` | Saved results and the three figures. |

```bash
pip install numpy scipy jax numpyro
python3 cr.py      # slow: MCMC
python3 mc.py
python3 robust.py
```

Settlement inputs are assumptions, not Indian data.
