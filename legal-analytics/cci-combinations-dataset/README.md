# CCI combinations dataset, 2011–2026

Every merger filing ("combination") listed on the Competition Commission of India's website,
1,501 rows, in one CSV.

| Column | Meaning |
|---|---|
| `combination_no` | CCI number, e.g. `C-2026/12/1500` |
| `parties` | Acquirer / parties as listed |
| `form` | Form I (short form), II (long form) or III |
| `route` | Ordinary (Section 31), Green Channel, or approved with modifications |
| `filed` | Date the notice was filed (DD/MM/YYYY) |
| `status` | Approved, deemed approved, notice not valid, approved with modification, and so on |
| `decided` | Date of CCI's decision, where there is one |

It was put together to measure how long CCI really takes: for the 318 ordinary Form I filings
from January 2023 to June 2026 that ended in approval, the typical decision took 49 calendar
days, and one in ten took more than 75. Calendar days include time CCI spent waiting for the
parties' answers.

Source: public listings on cci.gov.in, collected December 2026. Check against the CCI website
before relying on any single row.
