# Author: Sankalp Dharana (github.com/sankalp23-ceo). Built with Claude Code, 2026. MIT licence.
# Same test worlds, same data, two priors: standard normal pooling v a contaminated prior (10% chance a group is an outlier, sd 2.5)
import numpy as np, json
from scipy.special import expit, logit
src=open('mc.py').read(); a=src.index('# B: J'); b=src.index('def world'); c=src.index('B={}')
rng=np.random.default_rng(99); exec(src[a:b]); exec(src[b:c])
xb=x; def_w=ww
th2=np.concatenate([th,np.broadcast_to((MU[:,None,None]+2.5*xb),(len(MU),len(TA),len(xb)))],-1); w2=np.r_[.9*def_w,.1*def_w]
S={'normal':(th,def_w),'robust':(th2,w2)}
def fit(y,m,key):
    T,W0=S[key]; P_=expit(T); ll=y[:,None,None,None]*np.log(P_)+(m-y)[:,None,None,None]*np.log1p(-P_)
    L=np.exp(ll-ll.max(-1,keepdims=True))*W0; s=L.sum(-1); ml=np.log(s)+ll.max(-1); P=ml.sum(0)+prior; P=np.exp(P-P.max());P/=P.sum()
    W=(L/s[...,None])*P[None,:,:,None]; mean=(W*P_).sum((1,2,3)); v=P_.ravel();o=np.argsort(v);cu=np.cumsum(W.reshape(len(y),-1)[:,o],1);vo=v[o]
    return mean,np.array([(vo[np.searchsorted(q,.05)],vo[min(np.searchsorted(q,.95),len(v)-1)]) for q in cu])
R={}
for kind in('alike','moderate','one odd group','two camps'):
    for N in(150,300,600,1200):
        r={k:[[],[],[],[]] for k in S}
        for _ in range(400):
            p=world(kind);m=rng.multinomial(N,wt);y=rng.binomial(m,p)
            for k in S:
                q,iv=fit(y,m,k); r[k][0].append(1000*(wt*(p*np.log(p/q)+(1-p)*np.log((1-p)/(1-q)))).sum()); ok=(p>=iv[:,0])&(p<=iv[:,1]); r[k][1].append(ok.mean())
                if kind=='one odd group': j=p.argmax(); r[k][2].append(q[j]); r[k][3].append(ok[j])
        R[f'{kind}|{N}']={k:[round(float(np.mean(v)),3) for v in r[k] if v] for k in S}; print(kind,N,R[f'{kind}|{N}'])
json.dump(R,open('robust.json','w'),indent=1)
