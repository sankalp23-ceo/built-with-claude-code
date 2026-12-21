# Author: Sankalp Dharana (github.com/sankalp23-ceo). Built with Claude Code, 2026. MIT licence.
"""Section 34 case predictor. Target: chance the award is set aside or modified IF the court decides the petition.
Method: simulate many possible 'true' worlds, weight each by how well it explains the judge's past record (Bayes), then add case evidence."""
import numpy as np
from scipy.special import expit, logit
GROUNDS={'Tribunal composition':(52,70),'No proper notice':(5,22),'Invalid agreement':(5,21),'Beyond scope of reference':(15,118),'Patent illegality':(52,481),'Public policy':(35,392)} # Delhi HC 2021-24, Yadav et al 2026
def predict(ground,record=None,evidence=(),late='in time',N=200000,seed=1,tau=.4,trust=1.0):
    """record: {ground:(set_aside,decided)} for this judge. evidence: [(label, low, high, group)] = likelihood ratio range (80%); items in one group overlap.
    tau: typical spread between judges (log-odds), itself uncertain. trust: 1 = take evidence at face value, .5 = halve its weight."""
    if late=='beyond 120 days': return dict(p=0.,lo=0.,hi=0.,rule='s 34(3): outside three months plus 30 days',steps=[])
    r=np.random.default_rng(seed); names=list(GROUNDS); B={g:logit(r.beta(a+.5,n-a+.5,N)) for g,(a,n) in GROUNDS.items()}
    t=np.abs(r.normal(0,tau/.6745,N)); u=r.normal(0,1,N)*t; v={g:r.normal(0,1,N)*t*.5 for g in names}
    w=np.zeros(N)
    for g,(k,n) in (record or {}).items():
        e=B[g]+u+v[g]; w+=k*e-n*np.logaddexp(0,e)
    w=np.exp(w-w.max()); i=r.choice(N,N,p=w/w.sum()); ess=w.sum()**2/(w**2).sum()
    s=[('Ground alone',expit(B[ground]))]; x=B[ground][i]+u[i]+v[ground][i]; s.append(('After the judge’s record',expit(x)))
    seen={}
    for lab,lo,hi,grp in evidence:
        m=(np.log(lo)+np.log(hi))/2; sd=(np.log(hi)-np.log(lo))/2/1.2816; d=.4 if seen.get(grp) else 1.; seen[grp]=1   # overlapping evidence counts 40%
        x=x+trust*d*r.normal(m,sd,N); s.append((lab,expit(x)))
    if late=='91-120 days': pass
    p=expit(x); q=np.percentile(p,[5,95]); return dict(p=float(p.mean()),lo=float(q[0]),hi=float(q[1]),ess=float(ess),steps=[(a,float(b.mean())) for a,b in s],draws=p)
