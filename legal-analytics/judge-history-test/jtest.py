# Author: Sankalp Dharana (github.com/sankalp23-ceo). Built with Claude Code, 2026. MIT licence.
import numpy as np, json
from scipy.special import expit, logit
rng=np.random.default_rng(5); base=np.array([52/70,15/118,52/481,35/392]); G=4; J=12; K=3000; R={}
def judge_fit(k,n,tau=.4):   # k,n: judges x grounds
    t=np.abs(rng.normal(0,tau/.6745,K)); u=rng.normal(size=K)*t; v=rng.normal(size=(K,G))*t[:,None]*.5; e=logit(base)+u[:,None]+v; p=expit(e)
    l=k@np.log(p).T+(n-k)@np.log1p(-p).T; w=np.exp(l-l.max(1,keepdims=True)); w/=w.sum(1,keepdims=True); return w@p
def run(true_tau,n,reps=300,roster=False):
    a={x:[] for x in('raw','raw_g','bayes')}; rank=[]
    for _ in range(reps):
        mix=rng.dirichlet([.8,1.2,4,3.],J) if roster else np.tile([.06,.10,.46,.38],(J,1))
        p=expit(logit(base)+rng.normal(0,true_tau,(J,1))+rng.normal(0,true_tau*.5,(J,G)))
        N=np.array([rng.multinomial(n,m) for m in mix]); k=rng.binomial(N,p)
        kl=lambda q:float((mix*(p*np.log(p/q)+(1-p)*np.log((1-p)/(1-q)))).sum(1).mean()); b0=kl(np.tile(base,(J,1)))
        raw=((k.sum(1)+.5)/(n+1))[:,None]*np.ones((1,G)); a['raw'].append(b0-kl(raw)); a['raw_g'].append(b0-kl((k+.5)/(N+1))); a['bayes'].append(b0-kl(judge_fit(k,N)))
    return {x:[round(1000*float(np.mean(v)),1),round(1000*float(np.std(v)/np.sqrt(reps)),1)] for x,v in a.items()}
for tt in(0.,.3,.6):
    for n in(10,30,100,300): R[f'{tt}|{n}']=run(tt,n); print('spread',tt,'n',n,R[f'{tt}|{n}'])
R['roster|.3|100']=run(.3,100,roster=True); print('different rosters',R['roster|.3|100'])
# Roster illusion: two identical judges, different case mix
m1=np.array([.30,.10,.35,.25]); m2=np.array([.01,.10,.49,.40]); R['illusion']=[round(float(m1@base),3),round(float(m2@base),3)]; print(R['illusion'])
# Evidence: lawyer overstates log-LR by a factor
def cal(f,trust,n=200000):
    L0=logit(rng.choice(base,n,p=[.06,.10,.46,.38])); Y=rng.random(n)<expit(L0)
    # evidence score x ~ N(+-d/2,1)*: true log LR = d*x ; d=1.5
    d=1.5; x=rng.normal(np.where(Y,d/2,-d/2),1); q=np.clip(expit(L0+trust*f*d*x),1e-6,1-1e-6); ll=-(Y*np.log(q)+(1-Y)*np.log(1-q)).mean(); hi=q>.7
    return dict(logloss=round(float(ll),3),said=round(float(q[hi].mean()),3),happened=round(float(Y[hi].mean()),3))
R['evidence']={'none':cal(0,1),'honest':cal(1,1),'overstated x2':cal(2,1),'overstated x2, halved':cal(2,.5),'overstated x3':cal(3,1)}; print(json.dumps(R['evidence'],indent=0))
json.dump(R,open('jtest.json','w'),indent=1)
