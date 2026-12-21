# Author: Sankalp Dharana (github.com/sankalp23-ceo). Built with Claude Code, 2026. MIT licence.
"""Monte Carlo of final grade for shortlisted non-law electives.
Weights come from each course manual. Score distributions are judgement-based
assumptions for a student who is comfortable with writing/presenting, moderate in
Excel, and new to coding.
"""
import numpy as np, sys
rng = np.random.default_rng(7)
N = 50_000
SCENARIO = sys.argv[1] if len(sys.argv) > 1 else "base"

# component score distributions: triangular(min, mode, max) in %
D = {
    "particip":  (60, 82, 95),
    "mcq":       (60, 80, 95),
    "written":   (65, 80, 92),
    "fin_report":(60, 77, 90),
    "present":   (65, 82, 92),
    "excel":     (55, 75, 90),
    "coding":    (40, 68, 88),
    "exam":      (55, 72, 88),
    "practical": (68, 83, 94),
    "interview": (65, 82, 93),
    "group":     (60, 80, 92),
    "open_exam": (60, 77, 90),
    "sql":       (50, 72, 90),
    "completion":(85, 95, 100),
}
if SCENARIO == "coder":      # if already comfortable with Python
    D["coding"] = (60, 80, 93)
if SCENARIO == "excel_weak":
    D["excel"] = (45, 65, 85); D["fin_report"] = (55, 72, 88)

# (component, weight, n_draws, mode) ; mode: 'avg' | 'best_k' (k of n) | 'one'
COURSES = {
 "Professional Communication":      [("practical",10,1,"one"),("practical",10,1,"one"),("present",15,1,"one"),("interview",20,1,"one"),
                                      ("practical",10,1,"one"),("practical",10,1,"one"),("practical",10,1,"one"),("exam",15,1,"one")],
 "Sports Economics & Finance": [("mcq",30,3,"avg"),("particip",20,1,"one"),("fin_report",50,1,"one")],
 "Regional Politics":   [("particip",10,1,"one"),("present",30,1,"one"),("written",30,1,"one"),("written",30,1,"one")],
 "Social Media Studies":       [("particip",10,1,"one"),("present",20,1,"one"),("exam",30,1,"one"),("open_exam",40,1,"one")],
 "Excel to SQL":           [("sql",60,3,"avg"),("sql",40,1,"one")],
 "Literature Seminar":  [("written",30,1,"one"),("written",40,1,"one"),("written",30,1,"one")],
 "Comparative Politics":     [("particip",10,1,"one"),("completion",20,1,"one"),("written",20,1,"one"),("present",20,1,"one"),("exam",30,1,"one")],
}
WORKLOAD = {"Professional Communication":(25,35,55),"Sports Economics & Finance":(25,38,60),"Regional Politics":(30,45,65),
 "Social Media Studies":(30,45,65),"Excel to SQL":(30,50,80),"Literature Seminar":(30,42,60),"Comparative Politics":(30,45,65)}

def tri(name, size):
    a, m, b = D[name]; return rng.triangular(a, m, b, size)

# correlated shocks: one semester-wide factor (outside commitments, burnout) shared by all
# components; a per-course instructor-leniency factor; noise per component.
semester = rng.normal(0, 1, N)
res = {}
for c, comps in COURSES.items():
    lenient = rng.normal(0, 3.5, N)         # instructor marking leniency, pts
    total = np.zeros(N); contrib = []
    for name, w, n, mode in comps:
        draws = np.stack([tri(name, N) for _ in range(n)])
        if mode == "avg" or mode == "one": s = draws.mean(0)
        else: k = mode[1]; s = np.sort(draws, 0)[-k:].mean(0)
        shift = 4.0 * semester + lenient
        if name == "particip": shift = shift + 2.0 * semester   # attendance hit harder
        s = np.clip(s + shift, 0, 100)
        total += w / 100 * s; contrib.append((name, w, s))
    res[c] = (total, contrib)

def grade(x):
    return np.select([x>=80,x>=75,x>=70,x>=65,x>=60],["O","A+","A","A-","B+"],"B or below")

print(f"Scenario: {SCENARIO}   iterations: {N:,}\n")
print(f"{'Course':34s} {'mean':>5} {'P5':>5} {'P95':>5} {'P(O)':>6} {'P(>=A+)':>8} {'P(<A)':>6} {'work h':>7}")
rows=[]
for c,(t,_) in res.items():
    w = rng.triangular(*WORKLOAD[c], N)
    rows.append((c,t.mean(),np.percentile(t,5),np.percentile(t,95),(t>=80).mean(),(t>=75).mean(),(t<70).mean(),np.median(w)))
for r in sorted(rows,key=lambda r:-r[5]):
    print(f"{r[0]:34s} {r[1]:5.1f} {r[2]:5.1f} {r[3]:5.1f} {r[4]:6.0%} {r[5]:8.0%} {r[6]:6.0%} {r[7]:7.0f}")

# head-to-head: how often each course gives the highest mark in the same simulated semester
names=list(res); M=np.stack([res[n][0] for n in names])
win=np.bincount(M.argmax(0),minlength=len(names))/N
print("\nShare of simulated semesters in which each course gives the top mark:")
for n,p in sorted(zip(names,win),key=lambda x:-x[1]): print(f"  {n:34s} {p:5.0%}")

print("\nWhat drives each course's spread (share of variance, component-level):")
for c,(t,contrib) in res.items():
    parts=[(f"{n}({w}%)", np.cov(w/100*s,t)[0,1]/t.var()) for n,w,s in contrib]
    agg={}
    for k,v in parts: agg[k]=agg.get(k,0)+v
    top=sorted(agg.items(),key=lambda x:-x[1])[:2]
    print(f"  {c:34s} "+", ".join(f"{k} {v:.0%}" for k,v in top))
