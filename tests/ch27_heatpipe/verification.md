# Verification (fresh run): ch27 heat pipe, 0 degree, 40 W, 350 K

Verdict: Fix (not release-ready). Open items below.

Smoke test: PASS (import, version 0.0.8, EGDF fit, LinearRegressor).

Checks
- Library version recorded and matches the run: PASS (0.0.8)
- Process filter recorded with rule: PASS (Q[W]=40; Te_mean[K]=350 nearest whole; alpha=0)
- Parameters recorded: PARTIAL (flush=False, varS=True, verbose=False recorded; other library defaults not listed)
- Minimum readings recorded with source: PASS (5, user's figure; intake rule)
- Data size recorded: PASS (34,791 rows; 12,649 distinct; 14 in group)
- Small-group statement: PASS (14 < about 62 statistical count, so the group is small)
- S_local in 0 to 2: PASS (1.069)
- S_global quoted with EGDF only: PASS (1.758)
- Homogeneity verdict agrees with peaks: PASS (1 peak, homogeneous)
- Scedasticity verdict agrees with scale behaviour: PASS (scale 0.4, 0.2, 0.1 falls across readings; heteroscedastic)
- Scedasticity plot shown when heteroscedastic: PASS (custom plot)
- Density and membership plots present: PASS
- Library plots default style: PASS (no restyling)
- Flagged readings listed: PASS (none outside the bounds)
- Separate verifier (required: fewer than 500 readings): OPEN (the independent agent has not been run; needs the user to ask for a subagent)
- Analyst follow-up questions answered: OPEN (scale values are coarse in 0.1 steps; accept or refine)
- Report, scope note, reading guides: OPEN (report not built)
