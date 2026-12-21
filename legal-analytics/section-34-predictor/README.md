# Section 34 predictor

Estimates the chance that a court sets aside or modifies an arbitral award under section 34
of the Arbitration and Conciliation Act 1996, **if** the court decides the petition.

Open `Section_34_Predictor.html` in any browser. It runs offline, with the maths in the page.
`engine.py` is the same method in Python.

## How it works

1. **Ground alone.** Start from the base rate for the ground of challenge (patent illegality,
   public policy, tribunal composition and so on), from Delhi High Court decisions 2021–24 as
   reported in Yadav et al (2026).
2. **The judge's record.** Simulate many possible "true" worlds, each with its own judge
   effect, and weight each world by how well it explains this judge's past decisions (Bayes'
   rule with importance weights). A judge with three decisions moves the estimate a little; a
   judge with sixty moves it a lot. The spread between judges is itself uncertain.
3. **Case evidence.** Each piece of evidence is entered as a likelihood-ratio *range* (how
   much more often this feature shows up in petitions that succeed). Items that overlap are
   down-weighted so the same point is not counted twice, and a "trust" setting halves the
   weight of evidence if the person entering it tends to be optimistic.
4. **Limitation.** A petition filed beyond three months plus thirty days is out of time
   under s 34(3), and the predictor says so instead of giving a number.

The output is a mean probability with a 90% range and the estimate after each step, so you
can see which input moved it.

```bash
pip install numpy scipy
python3 -c "import engine; r = engine.predict('Patent illegality', record={'Patent illegality': (4, 20)}); print(r['p'], r['lo'], r['hi'])"
```

The spread between judges and the strength of each piece of evidence are assumptions. See
[judge-history-test](../judge-history-test) for how much a judge's record can be trusted.
