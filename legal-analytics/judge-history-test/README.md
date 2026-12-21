# Judge-history test

Forecasting tools often show "this judge sets aside 40% of awards". Is that number useful?

`jtest.py` checks this on **invented judges**, where the truth is known. For twelve simulated
judges and four grounds of challenge, it compares three ways of using a judge's record:

- **raw**: the judge's overall set-aside rate;
- **raw by ground**: the judge's rate for this ground;
- **Bayes**: the pooled model used in [section-34-predictor](../section-34-predictor).

Each is scored by how much closer it gets to the true probabilities than the plain base rate
for the ground (information gain, in thousandths of a nat; positive is better).

What the saved run (`jtest.json`) shows:

- When judges do not really differ, raw rates make forecasts much worse (−102 with ten past
  decisions per judge); the Bayesian version stays close to zero.
- When judges do differ, the Bayesian version gains, and gains more as records grow.
- **Roster illusion:** two identical judges can show raw set-aside rates of 30% and 11%
  only because they are given different mixes of cases.
- **Overstated evidence:** if a lawyer doubles the strength of their evidence, forecasts
  become overconfident (cases rated above 70% succeed only 67% of the time, against a stated
  90%). Halving the weight given to that evidence brings the forecasts back in line.

```bash
pip install numpy scipy
python3 jtest.py
```
