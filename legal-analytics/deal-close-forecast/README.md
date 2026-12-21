# Deal-close forecast

When will an Indian private equity deal actually close? Deal plans usually assume CCI
approves in 30 days. This Monte Carlo model replaces that assumption with CCI's real
waiting times and gives the odds of closing by each date.

**Example deal (fictional):** a PE fund buys 60% of an unlisted Indian company. Day 0 is
signing. The deal closes a few days after the last approval arrives. In parallel:

1. Prepare and file the CCI notice, then wait for CCI. Waiting times are drawn from the 318
   real ordinary Form I approvals in the [CCI dataset](../cci-combinations-dataset), including
   the share of notices found invalid and refiled.
2. Third-party consents (lenders, key contracts): an estimate.
3. Scenario B only: Press Note 3 government approval, needed where an investor in the fund is
   from a country sharing a land border with India: an estimate, as there is no public data.

The steps are correlated, because a deal that is slow in one place is usually slow in others.

```bash
pip install numpy
python3 deal_close_model.py     # the numbers
python3 deal_show.py            # watch it run step by step (--fast to skip the pauses)
```

Results from 200,000 runs (scenario A, no Press Note 3):

- the "file in a month, CCI in 30 days, close a week later" plan (day 67) is met 7% of the time;
- half of deals close by day 90;
- a long-stop date at day 127 covers nine deals in ten;
- CCI is the last approval to arrive in 93% of runs, so starting the CCI work early matters most.

With Press Note 3 the typical close moves to day 133 and the 90% long-stop to day 248.

Not tested against real closings. Filing preparation, consent and Press Note 3 times are
estimates.
