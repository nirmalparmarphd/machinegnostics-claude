# Intake rules

## Small or big: a decision rule

A problem is **small** when either of these is true:

1. **Too few readings for the precision the decision needs.** Work out the number of readings needed for a 95 per cent confidence interval of the mean, with half-width equal to the margin you accept:

   n = (1.96 × σ / margin)²

   Here σ is the spread of the readings. Use the margin the user states. If the user states none, use a quarter of the spread (margin = σ/4), which needs about 62 readings. Ask the user to confirm the margin when the decision depends on it.

2. **One reading could change the answer.** Test this by removing each reading in turn and refitting, then checking whether the conclusion changes. Report the reading whose removal changes the conclusion most.

A problem is **big** when neither holds, so statistics alone can answer the question with the readings available.

Size and small/big are different things. A file with 2,000,000 rows can still be a small-data problem if one reading decides the outcome.

## Sandbox or local: a compute rule

This decides where the work runs, not whether the problem is small.

- **Sandbox:** up to about 10,000 rows and 50 columns, and no deep learning.
- **Local script:** larger files, or any deep learning work.

Confirm the limits before relying on them. They can change with the environment.

## Verification tier

- **Separate verifier:** run it when the data has fewer than 500 rows, or when the report goes to a decision-maker. The user can flag a report as decision-grade in the request.
- **Report-level check:** for larger data, re-compute three to five key numbers from the raw data, and confirm every number in the report traces to a line of output.

## Per-stage checks

- Readings with an unknown collection method are flagged in the report.
- A forecast keeps time order when it splits the data.
- The test set is scored once, after every choice is final.
- No reading is removed without the user's written choice.
