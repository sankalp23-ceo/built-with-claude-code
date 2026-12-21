# Competition odds

Estimates the chance of being selected for at least one of three international competitions,
as a chain of gates that all have to open: the institution calls for applications, an internal
board selects you, the organisers admit the team, the trip is funded, the visa comes through,
and the dates fit the calendar.

What makes it more than multiplying probabilities:

- **Shared factors.** How the selection board rates the applicant, the funding climate, visa
  luck and organisers' appetite for the institution each affect several gates at once, so good
  and bad outcomes cluster the way they do in reality.
- **Linked decisions.** Competitions B and C are decided in the same window, so their
  selections are correlated (ρ = 0.75 by default).
- **Where it fails.** For each competition it reports which gate fails first, and the
  **leverage** of each gate: how much the chance of at least one trip rises if that one gate
  were certain. That points at the step worth working on.

```bash
pip install numpy
python3 mc_trip.py   # the full breakdown
python3 mc_var.py    # scenarios: as things stand, controllables fixed, board unconvinced; and the cost of correlation
```

All probabilities in the code are illustrative inputs, not data.
