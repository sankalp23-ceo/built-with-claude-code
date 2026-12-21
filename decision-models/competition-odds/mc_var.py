# Author: Sankalp Dharana (github.com/sankalp23-ceo). Built with Claude Code, 2026. MIT licence.
import numpy as np, math
from math import erf
N=200_000
Phi=np.vectorize(lambda x:0.5*(1.0+erf(x/math.sqrt(2.0))))
def logit(p): return math.log(p/(1-p))
def expit(x): return 1/(1+np.exp(-x))

def sim(sel_a2,sel_a1,sel_b,sel_c,rho=0.75,seed=7):
    rng=np.random.default_rng(seed)
    zB=rng.standard_normal(N); zF=rng.standard_normal(N)
    zV=rng.standard_normal(N); zO=rng.standard_normal(N)
    def P(b,s=None,w=0.0,sd=0.0):
        x=logit(b)+(w*s if s is not None else 0.0)+sd*rng.standard_normal(N)
        return expit(x)
    def flip(p): return rng.random(N)<p
    pc=P(0.80,sd=0.60); pm=P(0.50,sd=0.90)
    psm=P(sel_a2,zB,0.85,0.45); psn=P(sel_a1,zB,0.85,0.40)
    po=P(0.75,zO,0.45,0.35); pf=P(0.80,zF,0.60,0.40)
    pv=P(0.88,zV,0.70,0.30); pa=P(0.95,sd=0.30)
    hc=P(0.92,sd=0.35); hs=P(sel_b,zB,0.85,0.40); ho=P(0.82,zO,0.45,0.30)
    hf=P(0.78,zF,0.60,0.40); he=P(0.985,sd=0.25); ha=P(0.92,sd=0.35)
    rc=P(0.97,sd=0.20); rs=P(sel_c,zB,0.85,0.40); ro=P(0.80,zO,0.45,0.30)
    rf=P(0.85,zF,0.60,0.35); rv=P(0.85,zV,0.70,0.30); ra=P(0.72,sd=0.55)
    a=rng.standard_normal(N); b=rng.standard_normal(N)
    u_h=Phi(a); u_r=Phi(rho*a+math.sqrt(1-rho**2)*b)
    med=flip(pm)
    V=flip(pc)&flip(np.where(med,psm,psn))&flip(po)&flip(pf)&flip(pv)&flip(pa)
    H=flip(hc)&(u_h<hs)&flip(ho)&flip(hf)&flip(he)&flip(ha)
    R=flip(rc)&(u_r<rs)&flip(ro)&flip(rf)&flip(rv)&flip(ra)
    n=V.astype(int)+H.astype(int)+R.astype(int)
    return V.mean(),H.mean(),R.mean(),(n>=1).mean(),(n>=2).mean()

print('scenario                             A      B      C   >=1 trip   >=2')
b=sim(0.40,0.22,0.28,0.20)
print(f'as things stand                 {b[0]:5.1%}  {b[1]:5.1%}  {b[2]:5.1%}    {b[3]:5.1%}  {b[4]:5.1%}')
u=sim(0.55,0.32,0.40,0.28)
print(f'controllables fixed             {u[0]:5.1%}  {u[1]:5.1%}  {u[2]:5.1%}    {u[3]:5.1%}  {u[4]:5.1%}')
d=sim(0.30,0.16,0.20,0.14)
print(f'board still unconvinced         {d[0]:5.1%}  {d[1]:5.1%}  {d[2]:5.1%}    {d[3]:5.1%}  {d[4]:5.1%}')
print()
print('cost of B and C being decided in the same window:')
for r in (0.0,0.4,0.75,0.95):
    s=sim(0.40,0.22,0.28,0.20,rho=r)
    print(f'  correlation {r:4.2f} -> P(at least one trip) {s[3]:5.1%}')
