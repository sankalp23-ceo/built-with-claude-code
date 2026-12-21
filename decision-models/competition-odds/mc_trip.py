# Author: Sankalp Dharana (github.com/sankalp23-ceo). Built with Claude Code, 2026. MIT licence.
import numpy as np, math
from math import erf

N = 200_000
rng = np.random.default_rng(7)
Phi = np.vectorize(lambda x: 0.5*(1.0+erf(x/math.sqrt(2.0))))
def logit(p): return math.log(p/(1-p))
def expit(x): return 1/(1+np.exp(-x))

# ---- shared latent factors (epistemic, correlate the probabilities) ----
zBoard = rng.standard_normal(N)   # how the internal selection board rates the applicant
zFund  = rng.standard_normal(N)   # funding climate this budget year
zVisa  = rng.standard_normal(N)   # visa luck, shared across trips
zOrg   = rng.standard_normal(N)   # organisers' appetite for the university

def P(base, shared=None, w_shared=0.0, sd_own=0.0):
    x = logit(base) + (w_shared*shared if shared is not None else 0.0) + sd_own*rng.standard_normal(N)
    return expit(x)

# ---- Competition A (summer) ----
p_call_A = P(0.80, sd_own=0.60)                      # illustrative
p_med_open  = P(0.50, sd_own=0.90)                      # illustrative: a second track may or may not open
p_sel_med   = P(0.40, zBoard, 0.85, 0.45)               # illustrative
p_sel_neg   = P(0.22, zBoard, 0.85, 0.40)               # illustrative
p_org_A  = P(0.75, zOrg, 0.45, 0.35)                 # illustrative
p_fund_A = P(0.80, zFund, 0.60, 0.40)                # illustrative
p_visa_A = P(0.88, zVisa, 0.70, 0.30)                # illustrative
p_avail_A= P(0.95, sd_own=0.30)                      # illustrative

# ---- Competition B (autumn) ----
p_call_B   = P(0.92, sd_own=0.35)                      # illustrative
p_sel_B    = P(0.28, zBoard, 0.85, 0.40)               # illustrative
p_org_B    = P(0.82, zOrg, 0.45, 0.30)                 # illustrative
p_fund_B   = P(0.78, zFund, 0.60, 0.40)
p_entry_B  = P(0.985, sd_own=0.25)                     # illustrative
p_avail_B  = P(0.92, sd_own=0.35)                      # illustrative

# ---- Competition C (winter) ----
p_call_C  = P(0.97, sd_own=0.20)
p_sel_C   = P(0.20, zBoard, 0.85, 0.40)               # illustrative
p_org_C   = P(0.80, zOrg, 0.45, 0.30)                 # illustrative
p_fund_C  = P(0.85, zFund, 0.60, 0.35)
p_visa_C  = P(0.85, zVisa, 0.70, 0.30)                # illustrative
p_avail_C = P(0.72, sd_own=0.55)                      # illustrative

# ---- correlated coin flips: B and C are decided in the same selection window ----
rho = 0.75
a = rng.standard_normal(N); b = rng.standard_normal(N)
u_B  = Phi(a)
u_C = Phi(rho*a + math.sqrt(1-rho**2)*b)

def flip(p): return rng.random(N) < p

med = flip(p_med_open)
p_sel_A = np.where(med, p_sel_med, p_sel_neg)

sel_A = flip(p_sel_A)
sel_B   = u_B  < p_sel_B
sel_C  = u_C < p_sel_C

gates = {
 'A': [('call',p_call_A),('select',None),('organiser',p_org_A),
            ('funding',p_fund_A),('visa',p_visa_A),('available',p_avail_A)],
 'B':     [('call',p_call_B),('select',None),('organiser',p_org_B),
            ('funding',p_fund_B),('entry',p_entry_B),('available',p_avail_B)],
 'C':  [('call',p_call_C),('select',None),('organiser',p_org_C),
            ('funding',p_fund_C),('visa',p_visa_C),('available',p_avail_C)],
}
sels = {'A':sel_A,'B':sel_B,'C':sel_C}

def run(force=()):
    out = {}
    for comp, gl in gates.items():
        ok = np.ones(N, bool)
        for name, p in gl:
            key = f'{comp}.{name}'
            if key in force: continue
            ok &= sels[comp] if p is None else flip(p)
        out[comp] = ok
    return out

base = run()
v, h, pa = base['A'], base['B'], base['C']
n = v.astype(int)+h.astype(int)+pa.astype(int)

print('=== 200,000 iterations ===')
print(f'Competition A:                                         {v.mean():6.1%}')
print(f'Competition B:                                         {h.mean():6.1%}')
print(f'Competition C:                                         {pa.mean():6.1%}')
print(f'At least one funded trip:                              {(n>=1).mean():6.1%}')
print(f'Two or more:                                           {(n>=2).mean():6.1%}')
print(f'No trip at all:                                        {(n==0).mean():6.1%}')
print(f'Expected number of trips:                              {n.mean():.2f}')
print()
print('Competition A, split by whether the second track opens:')
print(f'  second track open     {v[med].mean():6.1%}   (of iterations: {med.mean():.0%})')
print(f'  main track only       {v[~med].mean():6.1%}')
print()
print('--- where Competition A fails (first gate to fail, in order) ---')
rem = np.ones(N, bool); rows=[]
for name, p in gates['A']:
    g = sels['A'] if p is None else flip(p)
    killed = rem & ~g
    rows.append((name, killed.mean())); rem = rem & g
for nm, k in rows: print(f'  {nm:<10} kills {k:6.1%} of all runs')
print(f'  {"survives":<10}       {rem.mean():6.1%}')
print()
print('--- leverage: force one gate to certainty, change in P(at least one trip) ---')
lev=[]
for comp, gl in gates.items():
    for name,_ in gl:
        r = run(force=(f'{comp}.{name}',))
        m = (r['A'].astype(int)+r['B'].astype(int)+r['C'].astype(int))>=1
        lev.append((f'{comp}.{name}', m.mean()-(n>=1).mean()))
for k, d in sorted(lev, key=lambda x:-x[1])[:8]:
    print(f'  {k:<22} {d:+6.1%}')
print()
r = run(force=('A.call','A.funding','A.visa','A.available',
               'B.call','B.funding','B.entry','B.available',
               'C.call','C.funding','C.visa','C.available'))
m = (r['A'].astype(int)+r['B'].astype(int)+r['C'].astype(int))>=1
print(f'Ceiling (every logistical gate goes right, only selection + organiser left): {m.mean():.1%}')
