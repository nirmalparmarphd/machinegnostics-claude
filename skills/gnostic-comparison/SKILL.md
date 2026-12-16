---
name: gnostic-comparison
description: Use this skill whenever the user asks how Machine Gnostics compares with statistics, what the gnostic view adds, whether two methods agree, why a gnostic result differs from a classical one, or which lens to use. It runs both lenses on the same data, sets the tolerance for agreement, and explains any disagreement.
---

# Gnostic comparison

Run both lenses on the same data and read the two answers side by side. Neither lens is ranked above the other. The aim is to show where the answers agree, where they differ, and which readings drive the difference.

Use `scale='auto'` for every model in this skill, unless the user asks for a specific scale value.

## Before running anything

1. **Set the tolerance for agreement.** Ask the user for the tolerance in the units of the answer, for example a percentage of the statistical estimate. If the user gives none, propose a default and ask them to confirm it. The tolerance belongs to the protocol, so it is fixed before any result is seen.
2. **Name the measures to compare.** Typically the fitted slope, the prediction at a stated point, and the metrics on the test set.
3. **Confirm the split.** Use the same training and test readings for both lenses.

## Procedure

1. Fit the statistical model (least squares) and the gnostic model on the same training readings. For regression, `scripts/ml_compare.py` in the gnostic-ml skill does this and writes the agreement table.
2. Compute the agreed measures for both on the same test readings.
3. Check each measure against the tolerance.
4. **If the answers agree within tolerance:** report both answers. Agreement adds confidence, and the decision rests on more than one reading of the data.
5. **If they disagree:**
   - Find the influential readings. For the statistical fit, find the readings whose removal moves the answer most. For the gnostic fit, read the weights.
   - Check the residuals and the weights for those readings.
   - Look at each influential reading's source and measurement conditions.
   - Record the decision: which readings changed the answer, and what was done about them. Keep them unless the user has decided otherwise.
6. Run `gnostic-plots` for the side-by-side comparison and the weight plot.
7. Write the comparison section of the report with `gnostic-report`.

## Choosing the lens for the situation

These are starting points, not rules. The user makes the final choice.

| Situation | Suggested approach |
|---|---|
| Large, clean data that meets standard assumptions | Statistics as the main lens, gnostic as a check |
| Small data where one reading can dominate | Add the gnostic lens beside statistics. Treat disagreement as a prompt to investigate |
| Small data with high stakes or known contamination | Resolve with Machine Gnostics. Keep the statistical answer alongside for comparison |
| Regulated work where the method must be explained | Report both lenses, with the tolerance and the influential readings stated |

## Rules

- Describe each lens. Do not rank them.
- A low gnostic weight is a reason to examine a reading, not a reason to delete it.
- Never change the tolerance after seeing the results.
- Report the library version and the split used.
- For the calculation details, read `references/comparison-procedure.md`.
