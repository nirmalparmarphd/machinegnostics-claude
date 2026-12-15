---
name: gnostic-setup
description: Use this skill at the start of any Machine Gnostics session, or when the user asks to install, check, verify, update or troubleshoot the machinegnostics library. It installs the latest library version unless the user names one, runs a smoke test, and records the version for the report.
---

# Gnostic setup

Confirm the library is installed and working before any analysis. Install the latest version unless the user names a specific one.

## Steps

1. Check the Python version with `python3 --version`. The library needs Python 3.9 or newer. Use 3.11 when available.
2. Check whether `machinegnostics` is installed, and which version.
3. **Choose the version.**
   - If the user named a version, install that version.
   - Otherwise install the latest release: `pip install --upgrade machinegnostics`.
   - Tell the user which package and version will be installed before running the command.
4. Run `python3 scripts/verify.py` from this skill's folder. It checks the import, reports the version, and runs a smoke test on a distribution function and on linear regression. Each check prints PASS or FAIL.
5. If the import fails, create a virtual environment (`python3 -m venv .mg-env`), activate it, and install again. Then run the verify script.
6. If a check fails, report the exact error message. Do not guess a fix.
7. When everything passes, tell the user in one line: library version, Python version, and that the smoke test passed. Record the version for the report.

## Rules

- Never install a package without telling the user what it is.
- Install PyTorch or any other large package only with the user's permission, every time. It is not part of setup.
- Record the library version in every report. Results depend on the version.
- If the sandbox has no network access, say so and stop. Do not attempt workarounds.
