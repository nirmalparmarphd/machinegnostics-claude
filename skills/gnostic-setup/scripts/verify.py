"""Verify that the machinegnostics library is installed and working.

Usage:
    python3 verify.py [--version X.Y.Z]

Without --version, the latest installed version is used as-is.
Exit code 0 means every check passed. Any other code means at least one failed.
"""

import argparse
import sys
import traceback

results = []


def check(name, fn):
    try:
        detail = fn()
        results.append((name, True, detail or ""))
    except Exception as exc:
        results.append((name, False, f"{type(exc).__name__}: {exc}"))


def check_import():
    import machinegnostics  # noqa: F401
    return "imported"


def check_version(expected):
    import machinegnostics
    found = getattr(machinegnostics, "__version__", None)
    if found is None:
        raise ValueError("version attribute not found")
    if expected and found != expected:
        raise ValueError(f"installed {found}, expected {expected}")
    return f"version {found}"


def check_distribution_function():
    import numpy as np
    from machinegnostics.magcal import EGDF

    data = np.array([0.5, 1.0, 1.2, 1.4, 1.5, 1.7, 2.0, 2.2, 9.0])
    EGDF().fit(data)
    return "EGDF fitted on 9 readings"


def check_regression():
    import numpy as np
    from machinegnostics.models import LinearRegressor

    X = np.arange(1, 11, dtype=float).reshape(-1, 1)
    y = 2.0 * X.ravel() + 1.0
    model = LinearRegressor()
    model.fit(X, y)
    preds = model.predict(X)
    if preds.shape[0] != X.shape[0]:
        raise ValueError("prediction length does not match input")
    return "LinearRegressor fitted and predicted"


def check_audit_classes():
    from machinegnostics import magcal
    names = ["EGDF", "ELDF", "DataHomogeneity", "DataScedasticity", "DataMembership",
             "IntervalAnalysis", "DataCluster"]
    missing = [n for n in names if not hasattr(magcal, n)]
    if missing:
        raise ImportError("missing from magcal: " + ", ".join(missing))
    return "audit classes present"


# Behaviours the skills were written against (library 0.0.8). A CHANGED line is not a failure:
# the library moved on, and the named rule must be re-checked before it is used.
def behaviours():
    import numpy as np
    from machinegnostics.models import LinearRegressor, LogisticRegressor

    X = np.arange(1, 11, dtype=float).reshape(-1, 1)
    y = 2.0 * X.ravel() + 1.0
    reg = LinearRegressor()
    fit_returns_none = reg.fit(X, y) is None
    intercept_first = np.allclose(np.ravel(reg.coefficients)[:2], [1.0, 2.0], atol=0.05)
    import logging
    logging.disable(logging.CRITICAL)  # the expected failure logs an error; it is not one here
    try:
        reg.score(X[:5], y[:5])
        score_fails_off_train = False
    except Exception:
        score_fails_off_train = True
    finally:
        logging.disable(logging.NOTSET)

    rng = np.random.default_rng(0)
    Xc = rng.normal(size=(40, 2))
    clf = LogisticRegressor()
    clf.fit(Xc, (Xc[:, 0] > 0).astype(int))
    clf_weights_ones = np.allclose(np.asarray(clf.weights, float), 1.0)

    return [
        ("fit() works in place and returns nothing", fit_returns_none, "gnostic-ml SKILL.md, Procedure 3"),
        ("regression coefficients come intercept first", intercept_first, "gnostic-ml SKILL.md, Rules"),
        ("LinearRegressor.score fails on held-out readings", score_fails_off_train, "gnostic-ml SKILL.md, Procedure 4"),
        ("classifier weights stay at ones (not stored)", clf_weights_ones, "gnostic-ml references/models.md, Classification notes"),
    ]


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--version", default=None, help="expected library version")
    args = parser.parse_args()

    print(f"Python {sys.version.split()[0]}")
    check("import machinegnostics", check_import)
    check("library version", lambda: check_version(args.version))
    check("distribution function (EGDF)", check_distribution_function)
    check("linear regression", check_regression)
    check("audit classes", check_audit_classes)

    failed = 0
    for name, ok, detail in results:
        print(f"[{'PASS' if ok else 'FAIL'}] {name}: {detail}")
        if not ok:
            failed += 1

    if failed:
        print(f"\n{failed} check(s) failed. Report the messages above; do not guess a fix.")
        return 1

    print("\nBehaviours the skills assume (written against 0.0.8):")
    changed = 0
    try:
        for name, same, rule in behaviours():
            print(f"[{'SAME' if same else 'CHANGED'}] {name}" + ("" if same else f" -> re-check {rule}"))
            changed += not same
    except Exception as exc:
        print(f"[CHANGED] behaviour checks could not run: {type(exc).__name__}: {exc}")
        changed += 1

    print("\nAll checks passed." + (f" {changed} behaviour(s) changed: re-check the rules named above." if changed else ""))
    return 0


if __name__ == "__main__":
    try:
        sys.exit(main())
    except Exception:
        traceback.print_exc()
        sys.exit(2)
