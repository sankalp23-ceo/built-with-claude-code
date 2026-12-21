# Elective grade simulator

Simulates the final grade in each shortlisted elective, using the assessment weights from each
course manual, and ranks them.

- Every assessment component (MCQs, participation, a written paper, a presentation, Excel,
  SQL, coding, an open-book exam...) gets a triangular score range for the student.
- One **semester-wide shock** (outside commitments, burnout) hits every component at once, and
  a per-course **marking leniency** factor shifts each course, so the courses are not treated
  as independent.
- Best-of and average-of components are handled as the manual specifies.

It prints, for each course: mean, 5th and 95th percentile, the chance of an O and of A+ or
better, the chance of falling below A, the typical workload in hours, which course gives
the top mark most often in the same simulated semester, and which component drives most of
each course's spread.

```bash
pip install numpy
python3 mc_final.py              # base case
python3 mc_final.py coder        # if already comfortable with Python
python3 mc_final.py excel_weak   # if Excel is a weak spot
```

The score ranges are estimates, not data. Course names are generic placeholders.
