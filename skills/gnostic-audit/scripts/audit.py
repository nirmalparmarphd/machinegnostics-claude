"""Gnostic audit of one column, per group: the numbers every report needs, from one run.

Usage:
  python audit.py --data data.csv --column TR --out audit_out
  python audit.py --data data.csv --column TR --group alpha --out audit_out
  python audit.py --data log.csv --column "TR[K/W]" --where "Q[W]=40" --where "Te_mean[K]=350" --dedup --group alpha
  python audit.py --values 49.2,50.8,50.1,49.6,51.0,58.0 --out audit_out

--where COL=VAL  keeps rows matching every filter (repeatable); a numeric VAL matches to the nearest whole number
--dedup          drops repeated rows, comparing only the columns used (value, --where and --group columns)
Install: pip install machinegnostics matplotlib pandas scipy

Prints a readable summary, and writes audit.json and two plots per group into --out:
  <group>_egdf.png      the library's EGDF plot (distribution, density, bounds, Z0), default style
  <group>_errorbar.png  classical 95% CI of the mean beside the gnostic interval pair
Every fit uses S='auto'. A step that fails is recorded as not computed, with the reason; it never stops the run.
"""
import argparse
import json
import logging
import sys
import warnings
from pathlib import Path

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import numpy as np

warnings.filterwarnings("ignore")
logging.disable(logging.WARNING)  # library log lines are replaced by the notes in audit.json

import machinegnostics
from machinegnostics.magcal import EGDF, ELDF, DataHomogeneity, DataScedasticity, IntervalAnalysis

SMALL = 4  # fewer readings than this: warn that results may not be reliable


def step(record, key, fn):
    try:
        record[key] = fn()
    except Exception as exc:
        record[key] = {"not_computed": f"{type(exc).__name__}: {exc}"}
    return record[key]


def classical(z):
    from scipy import stats
    n, m = len(z), float(np.mean(z))
    s = float(np.std(z, ddof=1)) if n > 1 else float("nan")
    h = float(stats.t.ppf(0.975, n - 1) * s / np.sqrt(n)) if n > 1 else float("nan")
    return {"mean": m, "sd": s, "ci95_low": m - h, "ci95_high": m + h}


def gnostic(z):
    egdf = EGDF(S="auto", verbose=False, flush=False)
    egdf.fit(z)
    order = np.argsort(z)
    f_i, h_i = np.empty(len(z)), np.empty(len(z))
    f_i[order] = egdf.fi.mean(axis=0)   # the library returns these in sorted order
    h_i[order] = egdf.hi.mean(axis=1)
    return egdf, {"z0": float(egdf.results()["z0"]), "S_global": float(egdf.params["S_global"])}, f_i, h_i


def homogeneity(egdf):
    h = DataHomogeneity(gdf=egdf, verbose=False)
    h.fit(plot=False)
    r = h.results()
    return {"is_homogeneous": bool(r["is_homogeneous"]), "peaks": int(r["num_maxima"]),
            "has_negative_pdf": bool(r.get("has_negative_pdf", False)), "scale": "S='auto'"}


def scedasticity(z):
    e = ELDF(varS=True, verbose=False, flush=False)
    e.fit(z)
    s = DataScedasticity(e)
    s.fit()
    r = s.results()
    return {"verdict": r["scedasticity"], "S_local": float(r["S_local"]), "scale": "ELDF varS=True, S='auto'"}


def shape(z):
    """Peaks and valleys of the ELDF density at the default settings, as in the book labs.
    The variable-scale ELDF is used only for the scedasticity verdict: its density shows many small peaks."""
    e = ELDF(verbose=False, flush=False)
    e.fit(z)
    x, d = e.di_points_n, e.results()["pdf_points"]
    peaks = [float(x[k]) for k in range(1, len(d) - 1) if d[k] > d[k - 1] and d[k] >= d[k + 1]]
    valleys = [float(x[k]) for k in range(1, len(d) - 1) if d[k] < d[k - 1] and d[k] <= d[k + 1]]
    return {"peaks": peaks, "valleys": valleys, "scale": "ELDF default, S='auto'"}


def intervals(z):
    ia = IntervalAnalysis(verbose=False)
    ia.fit(z)
    r = {k: float(v) for k, v in ia.results().items() if np.ndim(v) == 0}
    r["ordered"] = bool(r["ZL"] < r["Z0L"] <= r["Z0"] <= r["Z0U"] < r["ZU"])
    r["inside_typical"] = int(np.sum((z >= r["ZL"]) & (z <= r["ZU"])))
    r["inside_tolerance"] = int(np.sum((z >= r["Z0L"]) & (z <= r["Z0U"])))
    return r


def errorbar_plot(name, cls, iv, path):
    fig, ax = plt.subplots(figsize=(6, 4.5))
    ax.errorbar([0], [cls["mean"]], yerr=[[cls["mean"] - cls["ci95_low"]], [cls["ci95_high"] - cls["mean"]]],
                fmt="o", capsize=8, label="Classical: mean, 95% CI of the mean")
    z0 = iv["Z0"]
    ax.errorbar([1], [z0], yerr=[[z0 - iv["ZL"]], [iv["ZU"] - z0]], fmt="none", capsize=10, lw=1,
                label="Gnostic: typical data interval")
    ax.errorbar([1], [z0], yerr=[[z0 - iv["Z0L"]], [iv["Z0U"] - z0]], fmt="s", capsize=5, lw=3,
                label="Gnostic: Z0 and tolerance interval")
    ax.set_xticks([0, 1], ["Classical", "Gnostic"])
    ax.set_xlim(-0.6, 1.6)
    ax.grid(axis="y", alpha=0.3)
    ax.set_title(f"{name}: two lenses on the same readings (custom plot)")
    ax.legend(fontsize=8)
    fig.tight_layout()
    fig.savefig(path, dpi=150)
    plt.close(fig)


def audit_group(name, z, out):
    z = np.asarray(z, float)
    z = z[np.isfinite(z)]
    rec = {"group": str(name), "n": int(len(z))}
    if len(z) < SMALL:
        rec["warning"] = f"The dataset is too small (fewer than {SMALL} data points); results may not be reliable."
    step(rec, "classical", lambda: classical(z))
    fit = {}

    def _g():
        egdf, summary, f_i, h_i = gnostic(z)
        fit.update(egdf=egdf, f_i=f_i, h_i=h_i)
        return summary

    step(rec, "egdf", _g)
    if "egdf" in fit:
        step(rec, "homogeneity", lambda: homogeneity(fit["egdf"]))
    step(rec, "scedasticity", lambda: scedasticity(z))
    step(rec, "shape", lambda: shape(z))
    iv = step(rec, "intervals", lambda: intervals(z))

    if "f_i" in fit:
        typical = (iv["ZL"], iv["ZU"]) if "ZL" in iv else (-np.inf, np.inf)
        rows = sorted(({"index": int(i), "value": float(z[i]), "fidelity": float(fit["f_i"][i]),
                        "relevance": float(fit["h_i"][i]),
                        "outside_typical": bool(not typical[0] <= z[i] <= typical[1])} for i in range(len(z))),
                      key=lambda r: r["fidelity"])
        rec["lowest_fidelity"] = rows[:5]
        rec["outside_typical"] = [r for r in rows if r["outside_typical"]]
        fig_before = set(plt.get_fignums())
        try:
            fit["egdf"].plot(plot="both")
            new = [f for f in plt.get_fignums() if f not in fig_before]
            if new:
                plt.figure(new[-1]).savefig(out / f"{safe(name)}_egdf.png", dpi=150)
                rec.setdefault("plots", []).append(f"{safe(name)}_egdf.png")
        except Exception as exc:
            rec["egdf_plot"] = {"not_computed": f"{type(exc).__name__}: {exc}"}
        plt.close("all")
    if "ZL" in iv and "mean" in rec.get("classical", {}) and np.isfinite(rec["classical"]["sd"]):
        errorbar_plot(name, rec["classical"], iv, out / f"{safe(name)}_errorbar.png")
        rec.setdefault("plots", []).append(f"{safe(name)}_errorbar.png")
    return rec


def safe(name):
    return "".join(c if c.isalnum() or c in "-_." else "_" for c in str(name)) or "group"


def show(rec):
    f = lambda v: f"{v:.4g}" if isinstance(v, float) else str(v)
    print(f"\n== {rec['group']}: {rec['n']} readings")
    if "warning" in rec:
        print("  WARNING:", rec["warning"])
    for key in ("classical", "egdf", "homogeneity", "scedasticity", "shape", "intervals"):
        v = rec.get(key, {})
        if "not_computed" in v:
            print(f"  {key}: not computed ({v['not_computed']})")
            continue
        if key == "classical":
            print(f"  mean {f(v['mean'])}, sd {f(v['sd'])}, 95% CI of the mean [{f(v['ci95_low'])}, {f(v['ci95_high'])}]")
        elif key == "egdf":
            print(f"  Z0 (EGDF) {f(v['z0'])}, S_global {f(v['S_global'])}")
        elif key == "homogeneity":
            why = ", negative density found" if v.get("has_negative_pdf") else ""
            print(f"  homogeneous: {v['is_homogeneous']} ({v['peaks']} peak(s){why}, {v['scale']})")
        elif key == "scedasticity":
            print(f"  scedasticity: {v['verdict']} (S_local {f(v['S_local'])})")
        elif key == "shape":
            print(f"  ELDF density peaks {[round(p, 4) for p in v['peaks']]}, valleys {[round(p, 4) for p in v['valleys']]}")
        else:
            print(f"  Z0 {f(v['Z0'])}, tolerance [{f(v['Z0L'])}, {f(v['Z0U'])}] ({v['inside_tolerance']} inside), "
                  f"typical [{f(v['ZL'])}, {f(v['ZU'])}] ({v['inside_typical']}/{rec['n']} inside), ordered: {v['ordered']}")
    low = rec.get("lowest_fidelity", [])[:3]
    if low:
        print("  lowest fidelity: " + "; ".join(f"index {r['index']} value {f(r['value'])} f={r['fidelity']:.3f}" for r in low))
    out_t = rec.get("outside_typical", [])
    if out_t:
        print(f"  outside the typical data interval: {len(out_t)} reading(s), index " + ", ".join(str(r['index']) for r in out_t))


def main(argv=None):
    p = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    p.add_argument("--data")
    p.add_argument("--column")
    p.add_argument("--group", help="column that identifies the process; one audit per value")
    p.add_argument("--values", help="comma-separated readings, instead of --data")
    p.add_argument("--where", action="append", default=[], help="COL=VAL filter, repeatable")
    p.add_argument("--dedup", action="store_true", help="drop repeated rows on the columns used")
    p.add_argument("--out", default="audit_out")
    a = p.parse_args(argv)
    out = Path(a.out)
    out.mkdir(parents=True, exist_ok=True)

    if a.values:
        groups = {"readings": [float(v) for v in a.values.split(",") if v.strip()]}
    elif a.data and a.column:
        import pandas as pd
        df = pd.read_csv(a.data)
        print(f"{len(df):,} rows read")
        filters = [w.split("=", 1) for w in a.where]
        used = [a.column] + [c for c, _ in filters] + ([a.group] if a.group else [])
        missing = [c for c in used if c not in df.columns]
        if missing:
            sys.exit(f"column(s) {missing} not found; columns are: {', '.join(map(str, df.columns))}")
        if a.dedup:
            df = df.drop_duplicates(subset=list(dict.fromkeys(used)))
            print(f"{len(df):,} distinct rows on columns {used}")
        for c, v in filters:
            if pd.api.types.is_numeric_dtype(df[c]):
                df = df[(df[c] - float(v)).abs() < 0.5]
            else:
                df = df[df[c].astype(str) == v]
            print(f"{len(df):,} rows after {c} = {v}")
        col = pd.to_numeric(df[a.column], errors="coerce")
        dropped = int(col.isna().sum())
        if dropped:
            print(f"note: {dropped} non-numeric or empty value(s) in '{a.column}' were left out")
        groups = ({f"{a.group}={k}": col[g.index].values for k, g in df.groupby(a.group)} if a.group else {a.column: col.values})
    else:
        p.error("give --values, or --data with --column")

    print(f"machinegnostics {machinegnostics.__version__}, all fits at S='auto'")
    report = {"library_version": machinegnostics.__version__, "scale": "S='auto'",
              "groups": [audit_group(k, v, out) for k, v in groups.items()]}
    for rec in report["groups"]:
        show(rec)
    (out / "audit.json").write_text(json.dumps(report, indent=2))
    print(f"\nwrote {out / 'audit.json'} and the plots")
    return report


if __name__ == "__main__":
    main()
