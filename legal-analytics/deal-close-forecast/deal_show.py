# Author: Sankalp Dharana (github.com/sankalp23-ceo). Built with Claude Code, 2026. MIT licence.
"""Watch the deal-closing simulation run. Usage: python3 deal_show.py  (add --fast to skip pauses)
Same model and same answer as deal_close_model.py."""
import sys, time, numpy as np
import deal_close_model as m

fast = '--fast' in sys.argv
B, O, R, D, G, X = '\033[94m', '\033[93m', '\033[91m', '\033[2m', '\033[1m', '\033[0m'
def say(t='', w=.25): print(t, flush=True); time.sleep(0 if fast else w)
bar = lambda s, k=60, c=B: f'{c}{"#" * round(s * k)}{X}'
GUT = 67

say(f'\n{G}Example deal{X}  A PE fund buys 60% of an unlisted Indian company. Day 0 = signing.  {D}(fictional){X}')

# STEP 1 - the real CCI data
c = m.cci_days
say(f'\n{G}STEP 1  How long CCI really takes{X}   {len(c)} ordinary approvals filed Jan 2023 - Jun 2026  [data: cci.gov.in]')
edges = [0, 30, 45, 60, 75, 90, 120, 10_000]
h = np.histogram(c, edges)[0] / len(c)
for lo, hi, s in zip(edges, edges[1:], h):
    lab = f'{lo:>3} to {hi:<3} days' if hi < 10_000 else f'{lo:>3}+ days      '
    say(f'  {lab}  {s:6.1%}  {bar(s, 80, O if lo == 0 else B)}', .2)
say(f'  {D}Typical {int(np.median(c))} days. Only {np.mean(c <= 30):.0%} come within CCI\'s 30-day first-look window.{X}')
say(f'  {D}{m.invalid_rate:.1%} of notices were found invalid and had to be refiled.{X}')

# STEP 2 - the steps of the deal
say(f'\n{G}STEP 2  What has to happen before closing{X}   (side by side; the deal waits for the slowest)')
say(f'  1. Prepare and file CCI notice   20-45 days, usually 30        [estimate]', .4)
say(f'     CCI decision                  drawn from the real list above [data]', .4)
say(f'  2. Lender and contract consents  usually 35 days, 1 in 10 >75  [estimate]', .4)
say(f'  3. Completion paperwork          5-10 days after the last yes  [estimate]', .4)
say(f'  {D}Steps are linked: a messy deal tends to be messy everywhere (link 0.3).{X}')
say(f'  {D}The gut plan: 30 days to file + 30 days CCI + 1 week = day {GUT}.{X}')

# STEP 3 - first runs
close, drv, steps = m.run(False)
cci, cons = steps['CCI'], steps['Consents']
say(f'\n{G}STEP 3  Simulate {m.N:,} deals{X}   first 8 shown')
say(f'  {D}run   CCI done   consents done   slowest      closes   by day {GUT}?{X}')
for i in range(8):
    slow = 'CCI' if cci[i] >= cons[i] else 'Consents'
    ok = f'{B}yes{X}' if close[i] <= GUT else f'{R}no{X}'
    say(f'  {i+1:>3}   day {cci[i]:>4.0f}   day {cons[i]:>8.0f}    {slow:<9}  {O}day {close[i]:>4.0f}{X}   {ok}', .45)

# STEP 4 - convergence
say(f'\n{G}STEP 4  The answer settles{X}   chance of closing by day 90')
for n in (10, 100, 1000, 10_000, 50_000, m.N):
    say(f'  after {n:>7,} runs   {np.mean(close[:n] <= 90):6.1%}', .4)

# STEP 5 - spread
say(f'\n{G}STEP 5  When the deals closed{X}')
e = [0, 60, 75, 90, 105, 120, 150, 10_000]
h = np.histogram(close, e)[0] / m.N
for lo, hi, s in zip(e, e[1:], h):
    lab = f'day {lo:>3} to {hi:<3}' if hi < 10_000 else f'day {lo:>3}+      '
    say(f'  {lab}  {s:6.1%}  {bar(s, 80)}', .2)

# RESULT
say(f'\n{G}RESULT{X}')
for day in (GUT, 90, 120, 150):
    p = np.mean(close <= day)
    say(f'  Closed by day {day:>3}   {p:5.0%}  {bar(p, 50, R if day == GUT else B)}', .3)
p90 = int(np.percentile(close, 90))
say(f'\n  {G}Typical close: day {int(np.median(close))}.  Long-stop date for a 90% chance: day {p90}.{X}')
say(f'  CCI is the last approval in {drv["CCI"]:.0%} of runs. The gut plan works {np.mean(close <= GUT):.0%} of the time.')
say(f'  {D}CCI times are real; the other inputs are estimates. Not tested against real closings.{X}\n')
