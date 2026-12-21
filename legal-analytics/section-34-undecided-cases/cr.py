# Author: Sankalp Dharana (github.com/sankalp23-ceo). Built with Claude Code, 2026. MIT licence.
# Bayesian piecewise-constant competing-risks model fitted to published margins (cohort x outcome, outcome x time band)
import numpyro; numpyro.set_host_device_count(4)
import jax, jax.numpy as jnp, numpy as np, json, numpyro.distributions as dist
from numpyro.infer import MCMC, NUTS, init_to_value
jax.config.update('jax_enable_x64',True)
n=np.array([389,527,538,566]); names=['set aside','upheld','withdrawn/settled','other']
D=np.array([[32,94,62,30],[38,166,67,21],[20,74,65,19],[8,55,17,13]]) # other incl. modified
assert (D.sum(1)==[218,292,178,93]).all()
B=np.array([[7,9,13,9,37,23],[108,68,88,43,57,25],[30,15,22,51,57,36],[14,8,11,8,26,10]])
edges=np.array([0,1,3,6,12,24,60.]); w=np.diff(edges)
def expo(snap,M=24):  # snap = months after 1 Jan 2025
    u=(np.arange(M)+.5)/M*12
    age=snap+12*(3-np.arange(4))[:,None]+u[None]   # months at risk
    return np.clip(age[...,None]-edges[:-1],0,w)   # cohort,m,band
def model(E,sdg):
    mu=numpyro.sample('mu',dist.Normal(-4.5,1.5).expand([4]).to_event(1))
    s=numpyro.sample('s',dist.HalfNormal(1.).expand([4]).to_event(1))
    z=numpyro.sample('z',dist.Normal(0,1).expand([4,6]).to_event(2))
    lb=mu[:,None]+s[:,None]*jnp.cumsum(z,1)*jnp.array([.5]+[1.]*5)
    tau=numpyro.sample('tau',dist.HalfNormal(sdg)); c=numpyro.sample('c',dist.Normal(0,1).expand([4,4]).to_event(2))
    lh=lb[None]+tau*c[:,:,None]; h=jnp.exp(lh) # cohort,k,band
    numpyro.deterministic('lb',lb)
    H=h.sum(1) # cohort,band
    step=H[:,None,:]*E; cum=jnp.concatenate([jnp.zeros(step.shape[:2]+(1,)),jnp.cumsum(step,-1)[...,:-1]],-1)
    pb=(jnp.exp(-cum)*(-jnp.expm1(-step)))  # cohort,m,band any-cause
    pk=(pb[:,:,None,:]*(h/H[:,None,:])[:,None]).mean(1) # cohort,k,band
    P=pk.sum(-1); numpyro.deterministic('P',P)
    full=jnp.concatenate([P,1-P.sum(1,keepdims=True)],1)
    numpyro.sample('y',dist.Multinomial(total_count=n,probs=full),obs=np.c_[D,n-D.sum(1)])
    q=(pk/P[...,None]*(D/D.sum(0))[...,None]).sum(0); numpyro.deterministic('q',q)
    numpyro.sample('b',dist.Multinomial(total_count=B.sum(1),probs=q/q.sum(1,keepdims=True)),obs=B)
def cif(lb,t):
    h=np.exp(lb); H=h.sum(1); L=np.clip(t-edges[:-1],0,w); st=H*L; cum=np.c_[np.zeros(len(H)),np.cumsum(st,1)[:,:-1]]
    return ((np.exp(-cum)*(1-np.exp(-st)))[:,None]*h/H[:,None]).sum(-1)
q=lambda x:[round(float(v),4) for v in np.percentile(x,[5,50,95])]
out={}
for nm,snap,sd in[('jul25',7.,.5),('sep25',9.,.5),('dec25',12.,.5),('jul25_tight',7.,.15),('jul25_wide',7.,1.)]:
    m=MCMC(NUTS(model,target_accept_prob=.95,max_tree_depth=10,init_strategy=init_to_value(values=dict(mu=jnp.array([-5.5,-4.0,-4.8,-5.2]),s=jnp.full(4,.5),z=jnp.zeros((4,6)),tau=jnp.array(.2),c=jnp.zeros((4,4))))),num_warmup=1500,num_samples=1500,num_chains=4,progress_bar=False); m.run(jax.random.PRNGKey(7),expo(snap),sd)
    g=m.get_samples(); sm=numpyro.diagnostics.summary({k:v for k,v in m.get_samples(True).items() if k in('mu','s','z','tau','c')})
    r=dict(rhat=float(max(np.max(v['r_hat']) for v in sm.values())),ess=float(min(np.min(v['n_eff']) for v in sm.values())),div=int(m.get_extra_fields()['diverging'].sum()),tau=q(g['tau']))
    lb=np.array(g['lb'])
    for t in(6,12,24,36,48):
        F=cif(lb,t); r[f'm{t}']=dict(setaside=q(F[:,0]),upheld=q(F[:,1]),wd=q(F[:,2]),other=q(F[:,3]),pending=q(1-F.sum(1)),share_merits=q(F[:,0]/(F[:,0]+F[:,1])),share_resolved=q(F[:,0]/F.sum(1)))
    rng=np.random.default_rng(1); Pp=np.array(g['P']); full=np.concatenate([Pp,1-Pp.sum(2,keepdims=True)],2); rep=np.array([[rng.multinomial(n[c],full[i,c]/full[i,c].sum()) for c in range(4)] for i in range(0,6000,6)]); lo,hi=np.percentile(rep[...,:4],[5,95],axis=0); r['ppc_cover']=float(((D>=lo)&(D<=hi)).mean())
    qq=np.array(g['q'])[::6]; rb=np.array([[rng.multinomial(B[k].sum(),x[k]/x[k].sum()) for k in range(4)] for x in qq]); lo,hi=np.percentile(rb,[5,95],axis=0); r['ppc_time']=float(((B>=lo)&(B<=hi)).mean())
    out[nm]=r; print(nm,json.dumps(r),flush=True)
    if nm=='jul25': np.savez('cr.npz',lb=lb)
json.dump(out,open('cr.json','w'),indent=1)
