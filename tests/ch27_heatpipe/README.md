# End-to-end test: Chapter 27 heat pipe, one angle

Purpose: check that the plugin's pipeline runs from data to output.
Scope: 40 W and 350 K evaporator, 0 degree mounting angle (14 readings).

## Data

Download `database.csv` from the public repository
`nirmalparmarphd/machinegnostics-clphp` (path `src/database.csv`) and keep it
out of this repository.

## Run

    pip install machinegnostics==0.0.8 numpy pandas matplotlib
    python analysis_ch27_0deg.py --data database.csv --column TR[K/W] \
        --where "Q[W]=40" --where "Te_mean[K]=350" --where "alpha=0" \
        --dedup --out results

`run_output.txt` is the output from the sandbox run. The plots are the
library's default style.

## Known gaps (to fix before release)

- Scedasticity plot is not yet saved (the template still has a placeholder).
- No report document yet; the report format (PDF) is still to be built.
- Finer-scale homogeneity re-check (0.05) is not wired in.
