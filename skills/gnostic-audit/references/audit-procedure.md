# Audit procedure reference

## Library objects

| Test | Class | Input | Key outputs |
|---|---|---|---|
| Global distribution | `magcal.EGDF` | readings | fitted parameters, density, bounds |
| Local distribution | `magcal.ELDF` (variable scale parameter) | readings | scale parameter per reading |
| Homogeneity | `magcal.gdf.homogeneity.DataHomogeneity` | fitted `EGDF`; optional `min_height_ratio`, `smoothing_sigma` | `is_homogeneous`, `num_maxima` |
| Scedasticity | `magcal.gdf.scedasticity.DataScedasticity` | `ELDF` | `scedasticity` verdict |
| Outlier membership | `magcal.gdf.data_membership.DataMembership` | fitted `EGDF`; optional `tolerance` | flagged readings |

Check each name and its arguments with `inspect.signature` in the installed version before use. Record the version in the report.

## Homogeneity, step by step

1. Fit `EGDF` to the filtered readings.
2. Run `DataHomogeneity`. The verdict is homogeneous when the density has one maximum over the whole support.
3. The verdict is taken at `S='auto'`. If the user asks to zoom in, re-run at a smaller scale in the range 0.1 to 2: a coarse scale can merge two peaks into one.
4. Report the number of peaks and the scale parameter used for each run.

## Scedasticity, step by step

1. Choose the measurement levels to compare before looking at results. Write them down.
2. Fit `ELDF` with a variable scale parameter.
3. Run `DataScedasticity`. A constant scale parameter across readings means homoscedastic. A scale that changes with level means heteroscedastic.
4. Do not compare two processes here. Two groups at the same level with different spread is a homogeneity question.

## Outlier groups, step by step

1. Run `DataMembership` on the fitted `EGDF`.
2. List every flagged reading with its index, value and weight.
3. Keep every reading. Report the flagged ones and let the report show their effect.

## Output checklist

- Scedasticity plot included only when the verdict is heteroscedastic.
- Density and flagged-reading plots always included, each with a plain-language reading guide.
- A flagged reading that changes a verdict is shown in its own highlighted block with the reason.

- Every verdict states the scale parameter that produced it.
- Flagged readings are listed with index, value and weight.
- The number of readings in each group is stated.
- Bounds are reported only after the homogeneity and scedasticity checks pass.
