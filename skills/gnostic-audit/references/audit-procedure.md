# Audit procedure reference

`scripts/audit.py` runs every step below. This page says what each step computes, so its output can be read and explained.

## Library objects (checked on version 0.0.8)

| Test | Class | Input | Key outputs |
|---|---|---|---|
| Global distribution | `magcal.EGDF(S='auto', flush=False)` | readings | `results()["z0"]`, `params["S_global"]`, `fi` and `hi` per reading (in sorted order), bounds |
| Homogeneity | `magcal.DataHomogeneity(gdf=egdf)` | fitted `EGDF` | `is_homogeneous`, `num_maxima`, `has_negative_pdf` |
| Scedasticity | `magcal.DataScedasticity(eldf)` | `ELDF(varS=True)` | `scedasticity`, `S_local`, scale per reading |
| Shape | `magcal.ELDF()` at its defaults | readings | density `pdf_points` over `di_points_n`; its peaks and valleys |
| Intervals | `magcal.IntervalAnalysis()` | readings | `Z0`, `Z0L`, `Z0U`, `ZL`, `ZU`, `LB`, `UB`, `LSB`, `USB` |
| Sample bounds | `magcal.DataMembership(gdf=egdf)` | fitted `EGDF` | `fit()` returns `(LSB, USB)`; warns when the sample is not homogeneous |

If `verify.py` reports a CHANGED behaviour, or a name fails, check it with `inspect.signature` in the installed version. Record the version in the report.

## Homogeneity

1. The verdict is homogeneous when the EGDF density has one maximum and no negative part. A "not homogeneous" verdict with one peak comes from a negative density: say so.
2. The verdict is taken at `S='auto'`. If the user asks to zoom in, re-run at a smaller scale in the range 0.1 to 2: a coarse scale can merge two peaks into one.
3. Report the number of peaks and the scale parameter used for each run.

## Scedasticity

1. Choose the measurement levels to compare before looking at results. Write them down.
2. A constant scale parameter across readings means homoscedastic. A scale that changes with level means heteroscedastic.
3. Do not compare two processes here. Two groups at the same level with different spread is a homogeneity question.

## Unusual readings

1. List the readings with the lowest fidelity, and the readings outside the typical data interval, by index, value and fidelity.
2. Keep every reading. Report them as readings to examine, and let the report show their effect.

## Output checklist

- Scedasticity plot included only when the verdict is heteroscedastic.
- Density plot always included, with a plain-language reading guide.
- A reading that changes a verdict is shown in its own highlighted block with the reason.
- Every verdict states the scale parameter that produced it.
- Unusual readings are listed with index, value and fidelity.
- The number of readings in each group is stated.
- Bounds are reported only after the homogeneity and scedasticity checks pass.
