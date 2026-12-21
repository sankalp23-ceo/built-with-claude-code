# Legal analytics

Quantitative models of how Indian courts and regulators behave, built on public data. The
common method is simple: start from what the public record shows (a base rate), then update
it with what is known about this judge, this case or this deal, and report a range rather
than a single number.

| Project | Question it answers |
|---|---|
| [section-34-predictor](section-34-predictor) | What is the chance an arbitral award is set aside under s 34 of the Arbitration Act, given the ground, the judge's record and the case evidence? |
| [section-34-undecided-cases](section-34-undecided-cases) | Published s 34 statistics only count decided petitions. What happens to the ones still pending? |
| [judge-history-test](judge-history-test) | Does a judge's past record actually improve a forecast, or does it mislead? |
| [cci-combinations-dataset](cci-combinations-dataset) | Every merger filing the Competition Commission of India has listed, 2011–2026, as one CSV |
| [deal-close-forecast](deal-close-forecast) | When will an Indian PE deal actually close, once real CCI waiting times are used? |

None of these models has been tested on cases or deals decided after they were built. Inputs
marked "judgement" in the code are estimates. They are research tools, not legal advice.
