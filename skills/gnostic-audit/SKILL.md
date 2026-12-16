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
3. **Homogeneity.** Run `DataHomogeneity` on the fitted `EGDF`. Read `is_homogeneous` and `num_maxima`. Use `S='auto'` for the primary verdict. The automatic scale is chosen from the data and the distribution function. A fixed scale in the practical range 0.1 to 2 is an optional zoom view, used when the user asks to see the data differently or to look into a cluster breakdown. During the EDA, suggest that the user explore a few scale values (for example 0.1, 0.5, 1 and 2) to see the data differently; keep the primary analysis at `S='auto'` unless the user asks for a specific value. A small scale zooms in and can show small clusters; a large scale gives a smoother, zoomed-out view. A change in the number of peaks between views is an observation to explain in the report, not a failure of the primary verdict.
4. Not homogeneous is not a stop by itself. Run the scedasticity test (step 5) and apply the decision table below.
5. **Scedasticity.** Fit a local distribution function (`ELDF`, with a variable scale parameter) and run `DataScedasticity`. Read the `scedasticity` result. Compare spread across levels of the measurement, not across processes. Choose the levels before looking at the results.
6. **Outlier groups.** Run `DataMembership` on the `EGDF`. Always list the flagged readings by index, value and weight in the report. Keep every reading.
7. **Shape review.** Fit `ELDF` with a variable scale parameter (`varS=True`) and read its density. List each peak and each valley, with the value where it sits and how deep it is. Note where the scale parameter changes most. Report these as observations, and turn anything the analyst cannot explain into a follow-up question for the user (see the manager's Stage 4b).
8. **Bounds.** Once the checks pass, report the lower and upper bounds of normality from the `EGDF`.
8b. **Interval analysis, paired.** Run `IntervalAnalysis` on the group. It always gives a pair, and both intervals are reported together. Each lens reads the data differently, so state each reading in the report:
   - **Z0** is the gnostic mean. It is estimated deterministically from the probability model, not by a sampling formula, so it has no confidence interval of its own.
   - the **Z0 tolerance interval** (`Z0L` to `Z0U`) gives the **sensitivity of the centre**: how far Z0 moves when new data points are introduced inside the typical data interval. It is not a probability statement, and it is not a 95% interval.
   - the **typical data interval** (`ZL` to `ZU`) gives the **range the readings occupy**. Report the observed count of readings inside it, out of the total.
   - Report the count of readings inside the tolerance interval as well, and expect it to be low, because that interval describes the centre, not the readings.
   - The pair always shares one centre, Z0, and nests: ZL < Z0L < Z0 < Z0U < ZU. Check this ordering before reporting. If it does not hold, stop and report it to the user; do not draw or describe the pair until it is explained.
   - Set the gnostic pair beside the classical 95% confidence interval of the mean. That is the only classical interval shown beside it. Explain that the two lenses answer different questions. Never describe a gnostic interval as a 95% or 100% probability interval.
   For small data, every confidence interval computed in the exploratory analysis is paired with this gnostic interval analysis. Below 4 readings, the pair still runs, with the small-dataset warning: the dataset is too small (fewer than 4 data points) and the results may not be reliable.
   The pair is nested around one shared centre. Check the ordering every time: ZL < Z0L < Z0 < Z0U < ZU. The tolerance interval lies inside the typical data interval, and both carry the same Z0 as their centre. The two intervals need not be symmetric about Z0. If the ordering fails, stop, and report it as a fault in the fit before reading either interval.
   Role of the tolerance interval, as the user set it: for repeated experiments, the Z0 tolerance interval is used as the uncertainty of the centre, in the same role a confidence interval plays for instrument uncertainty. State that role plainly. The library states no probability level for it, so never describe it as "95% of repeated measurements" or as having the probability meaning of a confidence interval. Report the classical 95% CI of the mean beside it.
   Plot the error-bar comparison with `gnostic-plots` for every numeric column analysed in the EDA, with the gnostic pair computed alongside. `IntervalAnalysis` is deterministic and can take longer than the classical intervals, so tell the user before running it on a large group.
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
- Test result (library 0.0.8, pooled 40 W, 350 K group across all angles, 89 readings, at scale 0.1): the loop did not converge in 5 rounds. It removed readings every round (89, 48, 25, 13, 8) and never reached a homogeneous cluster. Do not run it silently. After each round, show the user the cluster and the readings removed, and ask before the next round. If a round removes more than half of the readings, stop and ask the user how to group the data instead.
- `varS=True` requires `S='auto'` in the library, so the variable-scale verdict is always taken at the automatic scale.
- The cluster loop is tested in `scripts/cluster_loop.py`. On a dataset with a main process and a micro-process it removes the micro-process in one round and passes homogeneity in the next. Use `S='auto'` in the loop. The earlier non-convergence on the chapter 27 pooled group came from a manual scale of 0.1, not from the default.
- Each round uses only the readings of the main cluster from the round before. Record the readings removed at each round and the reason.
- The main cluster of each round must contain at least 4 readings. If a round leaves fewer than 4, stop, warn the user that the cluster is too small to describe the process, and ask how to proceed. Do not run a further round.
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
