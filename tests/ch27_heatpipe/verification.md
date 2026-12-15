# Verification: ch27 heat pipe, 0 degree, 40 W, 350 K

Verdict: **Fix** (not released). Failures can be corrected in the script or report.

## Smoke test (gnostic-setup/scripts/verify.py, library 0.0.8)

- [PASS] import machinegnostics
- [PASS] library version 0.0.8
- [PASS] EGDF fitted on 9 readings
- [PASS] LinearRegressor fitted and predicted

## Checklist

| Item | Result | Note |
|---|---|---|
| Library version recorded and matches | PASS | 0.0.8 in run_output.txt |
| Process filter recorded | PASS | Q[W]=40, Te_mean[K]=350, alpha=0 |
| Parameters recorded | FAIL | Scale settings, tolerance and n_points not yet written into the report setup section |
| Minimum readings figure recorded | PASS | MIN_READINGS=5 (test value; the report must state its source) |
| Data size recorded (filtered and full) | PASS | 34,791 rows; 12,649 distinct readings; 14 in this group |
| Local scale S_local in 0 to 2 | PASS | 1.069 |
| Global scale S_global quoted with EGDF only | PASS | 1.758 quoted from EGDF |
| Homogeneity verdict agrees with the number of peaks | PASS | homo.picks holds 1 peak; verdict homogeneous |
| Scedasticity verdict agrees with scale behaviour | OPEN | Verdict heteroscedastic; scale parameter values not yet compared across the range |
| Scedasticity plot shown when heteroscedastic | PASS | Custom plot saved (scedasticity_TR_K_W.png) |
| Density and flagged-reading plots present | PASS | egdf and membership plots saved |
| Each plot has a reading guide | PASS | Captions in the report |
| Library plots keep default style | PASS | Library plot methods, no restyling |
| Scope note as last section | PASS | Report section 13 |
| Minimum readings note present | PASS | Setup and limitations sections |
| Every report number in script output | PASS | Run output matches the script's printed numbers |

## Status after the second pass

Verdict: **Fix** for the scale-setting record and the minimum-readings source; all other checks pass. The report is `report_ch27_0deg.pdf`.

## Open items before release

1. Find the peak count attribute and confirm the homogeneity verdict against the density.
2. Add the scedasticity plot to the template, shown when the verdict is heteroscedastic.
3. Confirm the minimum readings source with the data owner (report item 12).
4. Note in the report that 14 readings is below the statistical count for this group; the verdict depends on the stated minimum.
