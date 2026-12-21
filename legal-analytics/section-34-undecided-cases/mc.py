# Author: Sankalp Dharana (github.com/sankalp23-ceo). Built with Claude Code, 2026. MIT licence.
import numpy as np, json
from scipy.special import expit, logit
from scipy.stats import beta, fisher_exact, binom
rng=np.random.default_rng(16122026); R={}
lb=np.load('cr.npz')['lb']; edges=np.array([0,1,3,6,12,24,60.]); w=np.diff(edges)
def cif(t):
    h=np.exp(lb);H=h.sum(1);L=np.clip(t-edges[:-1],0,w);st=H*L;cum=np.c_[np.zeros(len(H)),np.cumsum(st,1)[:,:-1]]
    return ((np.exp(-cum)*(1-np.exp(-st)))[:,None]*h/H[:,None]).sum(-1)
F=cif(48); sh=F[:,0]/(F[:,0]+F[:,1]); naive=98/487
F12=cif(12); R['H1']=dict(naive=naive,p_share48_gt_naive=float((sh>naive).mean()),p_48_gt_12=float((sh>F12[:,0]/(F12[:,0]+F12[:,1])).mean()),ratio=[float(x) for x in np.percentile(sh/naive,[5,50,95])])
# government contrast
a=rng.beta(50.5,291.5,400000);b=rng.beta(95.5,345.5,400000); R['gov']=dict(diff=[float(x) for x in np.percentile(b-a,[2.5,50,97.5])],p=float((b>a).mean()))
# B: J filing-known groups. EB-free: integrate tau on grid by quadrature
J=12; wt=np.array([.2,.15,.12,.1,.09,.08,.07,.06,.05,.04,.02,.02]); x,ww=np.polynomial.hermite_e.hermegauss(25); ww=ww/ww.sum()
MU=np.linspace(-4,2,61); TA=np.array([.02,.1,.2,.3,.45,.6,.8,1.,1.3,1.7]); 
th=MU[:,None,None]+TA[None,:,None]*x; pth=expit(th); lpt=np.log(pth); lqt=np.log1p(-pth)
prior=-.5*((MU+1.5)/1.0)**2
prior=prior[:,None]-.5*TA[None,:]**2+np.log(np.gradient(TA))[None,:]
def partial(y,m):
    ll=y[:,None,None,None]*lpt+(m-y)[:,None,None,None]*lqt; L=np.exp(ll-ll.max(-1,keepdims=True))*ww; s=L.sum(-1); ml=np.log(s)+ll.max(-1)
    P=ml.sum(0)+prior; P=np.exp(P-P.max()); P/=P.sum(); W=(L/s[...,None])*P[None,:,:,None]   # J,mu,tau,node
    mean=(W*pth).sum((1,2,3)); v=pth.ravel(); o=np.argsort(v); cum=np.cumsum(W.reshape(len(y),-1)[:,o],1)
    iv=[(v[o][np.searchsorted(c,.05)],v[o][min(np.searchsorted(c,.95),len(v)-1)]) for c in cum]; return mean,np.array(iv)
def world(kind):
    base=logit(.186)
    if kind=='alike': return np.full(J,.186)
    if kind=='moderate': return expit(base+rng.normal(0,.5,J))
    if kind=='one odd group': 
        p=np.full(J,.12); p[rng.integers(5,J)]=.74; return p
    if kind=='two camps': return np.where(rng.random(J)<.5,.05,.40)
B={}
for kind in('alike','moderate','one odd group','two camps'):
    for N in(150,300,600,1200):
        o={k:[] for k in('complete','none','partial')};cov=[];odd=[];win=[]
        for r in range(400):
            p=world(kind);m=rng.multinomial(N,wt);y=rng.binomial(m,p)
            kl=lambda q:float((wt*(p*np.log(p/q)+(1-p)*np.log((1-p)/(1-q)))).sum())*1000
            q,iv=partial(y,m); A=kl(np.full(J,(y.sum()+.5)/(N+1)));C=kl((y+.5)/(m+1));Q=kl(q)
            o['complete'].append(A);o['none'].append(C);o['partial'].append(Q);cov.append(((p>=iv[:,0])&(p<=iv[:,1])).mean());win.append(Q<min(A,C))
            if kind=='one odd group': k=p.argmax(); odd.append((q[k],iv[k,0]<=p[k]<=iv[k,1]))
        B[f'{kind}|{N}']={k:round(float(np.mean(v)),2) for k,v in o.items()}|{'se':round(float(np.std(np.array(o['partial'])-np.array(o['none']))/20),2),'cov':round(float(np.mean(cov)),3),'best_of_three':round(float(np.mean(win)),2)}|({'odd_est':round(float(np.mean([a for a,_ in odd])),3),'odd_cov':round(float(np.mean([b for _,b in odd])),3)} if odd else {})
        print(kind,N,B[f'{kind}|{N}'])
R['B']=B
# C: power to see a post-Bhadra change in composition success, 52/70 before
pw={}
for new in(.85,.90,.95):
    for m in(15,30,60,120,240):
        y=np.arange(m+1);pr=binom.pmf(y,m,new); post=[]
        old=rng.beta(52.5,18.5,20000)
        for yy in y: post.append((rng.beta(yy+.5,m-yy+.5,20000)>old).mean())
        pw[f'{new}|{m}']=round(float((pr*(np.array(post)>.95)).sum()),2)
R['power']=pw
# how often does the 'no change' world give a false alarm
R['false']={m:round(float(sum(binom.pmf(y,m,52/70)*((rng.beta(y+.5,m-y+.5,20000)>rng.beta(52.5,18.5,20000)).mean()>.95) for y in range(m+1))),3) for m in(30,120)}
# D: invented award, creditor's view. 100 units. Outcomes to 48m from model; undecided at 48m treated by resampling resolved mix (assumption)
N=200000; i=rng.integers(0,len(lb),N); g=sh[i]
t=rng.triangular(.5,2.,5.,N); ir=rng.triangular(.06,.09,.12,N); dr=rng.triangular(.08,.11,.15,N); c=rng.triangular(1,3,8,N); rec=rng.triangular(0,.25,.6,N)
f=lambda g,t,ir,dr,c,rec:((1-g)+g*rec)*100*(1+ir*t)/(1+dr)**t-c
V=f(g,t,ir,dr,c,rec); X=dict(zip(['Chance of set-aside','Years to decision','Interest rate on award','Discount rate','Legal cost','Recovery if set aside'],(g,t,ir,dr,c,rec)))
med=[np.median(v) for v in X.values()];tor={}
for j,(k,v) in enumerate(X.items()):
    z=[]
    for qn in(5,95): a=list(med);a[j]=np.percentile(v,qn);z.append(round(float(f(*a)),1))
    tor[k]=z
W=np.where(rng.random(N)<g,rec,1.)*100*(1+ir*t)/(1+dr)**t-c
R['D']=dict(expected=[round(float(v),1) for v in np.percentile(V,[5,50,95])],mean=round(float(V.mean()),1),actual=[round(float(v),1) for v in np.percentile(W,[5,50,95])],p_under50=round(float((W<50).mean()),3),p_under_mean=round(float((W<V.mean()).mean()),3),tornado=tor)
# bargaining: settlement needs debtor_gap: (p_debtor-p_creditor)*(1-rec)*award_pv < joint costs
pv=100*(1+ir*t)/(1+dr)**t; jc=c+rng.triangular(1,3,8,N); gap=jc/((1-rec)*pv); R['D']['max_gap_points']=[round(float(v)*100,1) for v in np.percentile(gap,[5,50,95])]
json.dump(R,open('mc.json','w'),indent=1); print(json.dumps({k:v for k,v in R.items() if k!='B'},indent=0))
