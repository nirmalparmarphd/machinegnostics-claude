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


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--version", default=None, help="expected library version")
    args = parser.parse_args()

    print(f"Python {sys.version.split()[0]}")
    check("import machinegnostics", check_import)
    check("library version", lambda: check_version(args.version))
    check("distribution function (EGDF)", check_distribution_function)
    check("linear regression", check_regression)

    failed = 0
    for name, ok, detail in results:
        print(f"[{'PASS' if ok else 'FAIL'}] {name}: {detail}")
        if not ok:
            failed += 1

    if failed:
        print(f"\n{failed} check(s) failed. Report the messages above; do not guess a fix.")
        return 1
    print("\nAll checks passed.")
    return 0


if __name__ == "__main__":
    try:
        sys.exit(main())
    except Exception:
        traceback.print_exc()
        sys.exit(2)
