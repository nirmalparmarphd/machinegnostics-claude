---
name: gnostic-audit
description: Use this skill before any model is built, or when the user asks to check data quality, test whether readings come from one process, test whether the spread is constant, find outlier groups, or audit a dataset with gnostic tests. It runs the gnostic data tests in the order the book sets, and records a verdict for each.
---

# Gnostic audit

Run the gnostic tests before any modelling. Each test gives a verdict, and each verdict calls for a specific action. Nothing is removed silently.

## Order of tests

1. **Homogeneity.** Do the readings come from one process?
2. **Scedasticity.** Is the spread constant across the range of the data?
3. **Outlier groups.** Are there readings far from the centre, and do they cluster?

Run them in this order. A model's bounds depend on these verdicts, so do not read bounds before the checks pass.

## Procedure

1. Confirm the process filter from the intake stage. Run the audit only on the filtered group.
2. Fit a global distribution function (`EGDF`) to the group.
3. **Homogeneity.** Run `DataHomogeneity` on the fitted `EGDF`. Read `is_homogeneous` and `num_maxima`. Re-run at a finer scale parameter (0.05) and report both verdicts with the scale parameter stated.
4. Not homogeneous is not a stop by itself. Run the scedasticity test (step 5) and apply the decision table below.
5. **Scedasticity.** Fit a local distribution function (`ELDF`, with a variable scale parameter) and run `DataScedasticity`. Read the `scedasticity` result. Compare spread across levels of the measurement, not across processes. Choose the levels before looking at the results.
6. **Outlier groups.** Run `DataMembership` on the `EGDF`. Always list the flagged readings by index, value and weight in the report. Keep every reading.
7. **Shape review.** Fit `ELDF` with a variable scale parameter (`varS=True`) and read its density. List each peak and each valley, with the value where it sits and how deep it is. Note where the scale parameter changes most. Report these as observations, and turn anything the analyst cannot explain into a follow-up question for the user (see the manager's Stage 4b).
8. **Bounds.** Once the checks pass, report the lower and upper bounds of normality from the `EGDF`.
8b. **Interval analysis, paired.** Run `IntervalAnalysis` on the group. It always gives a pair, and both intervals are reported together:
   - the **Z0 tolerance interval** (`Z0L` to `Z0U`), which covers the typical value, set beside the classical 95% confidence interval of the mean;
   - the **typical data interval** (`ZL` to `ZU`), which covers where the readings lie, set beside the classical 95% interval of the readings.
   For small data, every confidence interval computed in the exploratory analysis is paired with this gnostic interval analysis. Report the two side by side with the same group and parameters, and state where they agree or differ.
9. Plot with `gnostic-plots`. Always show the density (for homogeneity) and the flagged readings. Show the spread-across-levels plot (for scedasticity) only when the verdict is heteroscedastic; the verdict text still appears for homoscedastic data.
   - Give each plot a short plain-language reading guide written for someone new to the theory: what the axes mean, what to look for, and what this result means for the data.
   - When a flagged reading changes a verdict, show it in its own highlighted block with the reason it matters.
10. Write the audit section of the report with `gnostic-report`.

## Decision table: EGDF homogeneity and ELDF scedasticity

| EGDF (homogeneity) | ELDF (scedasticity) | Action |
|---|---|---|
| Homogeneous | Homoscedastic | Model with the standard settings |
| Homogeneous | Heteroscedastic | Proceed with homoscedastic settings (one constant scale), and report the heteroscedastic verdict as a finding |
| Not homogeneous | Heteroscedastic | Extract the main data cluster and repeat the audit on it. Repeat until a homogeneous main cluster is found, for at most 5 rounds. Show the user every round: the cluster found, its size, and the verdicts |
| Not homogeneous | Homoscedastic | Not yet set by the user. Ask the user before choosing a split |

Rules for the cluster loop:
- Each round uses only the readings of the main cluster from the round before. Record the readings removed at each round and the reason.
- Stop as soon as a round is homogeneous. If no round is homogeneous after 5 rounds, stop and report the rounds to the user; do not continue.
- No reading is removed without the user's written decision. Show the user the cluster and ask for confirmation before each round. A cluster removed without that confirmation is not valid.

## Verdict actions

| Verdict | Action |
|---|---|
| Homogeneous | Model the group as a whole |
| Not homogeneous | Split the group, or add a grouping variable, then repeat the audit |
| Homoscedastic | One scale parameter is enough |
| Heteroscedastic | Use a variable scale parameter |
| Outlier groups present | Keep the readings, investigate the cause, report their weights |
| Small group (any confidence interval in the EDA) | Run the paired gnostic interval analysis alongside each confidence interval |

## Rules

- No reading is removed without the user's written decision. If the user asks for removal, record the decision and the reason.
- Report every verdict together with the scale parameter that produced it.
- Confirm class names, arguments and result attributes against the installed library before relying on them. Run `inspect` if one fails.
- For the full procedure, read `references/audit-procedure.md`.
