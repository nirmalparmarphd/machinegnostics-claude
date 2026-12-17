# machinegnostics-claude

A Claude plugin for the Machine Gnostics Python library (`machinegnostics`). It runs gnostic analyses on data you supply and writes a report with the results, plots and the script that reproduces them.

Version 0.1.0 (local development, not yet published). Licence: GPL-3.0-only.

## Skills

- `machine-gnostics`: the manager. Takes a question and data through the stages: setup, question, data intake, cleaning, exploration, splitting, modelling, testing, verification and report.
- `gnostic-setup`: installs the library and runs the smoke test (`scripts/verify.py`).
- `gnostic-fundamentals`: the concepts behind gnostic analysis (EGDF, ELDF, Z0, intervals).
- `gnostic-audit`: homogeneity, scedasticity and outlier groups, with the paired gnostic intervals.
- `gnostic-plots`: library plots and the error-bar comparison plot.
- `gnostic-report`: the report (Word, PDF or HTML) and the `analysis_<name>.py` script that reproduces it.
- `gnostic-ml`: gnostic models for regression and classification.
- `gnostic-comparison`: gnostic and classical results side by side, with the agreement tolerance set by the user.
- `gnostic-verify`: the verification checklist and the release verdict.

## Agent

- `gnostic-verifier`: an independent check of a finished analysis. It does not see the working notes. It is used for groups under 500 readings and for decision-grade work.

## Install

Build the package from this repository:

```
zip -r .build/machinegnostics-claude.plugin .claude-plugin agents skills README.md -x "*.DS_Store"
```

Install the `.plugin` file in Claude. Then ask Claude to run `gnostic-setup`, which installs `machinegnostics` and runs the smoke test.

## Requirements

- Python 3.9 or newer. The library declares `Requires-Python >=3.9`.
- `machinegnostics` 0.0.8 is the tested version. The plugin installs the latest release unless you ask for a specific version, and it tells you which version it installed.
- For the report script: `numpy`, `pandas`, `matplotlib`, `scipy`.
- For the model comparison (`gnostic-ml` script): `scikit-learn`, `pandas`, `matplotlib`, `numpy`. The standard models come from scikit-learn.

## Scale

Every fit uses `S = 'auto'`. Fixed scale values are optional zoom views, used only when you ask for them.

## Official resources

- Documentation with code examples: https://docs.machinegnostics.com
- Tutorials: https://github.com/MachineGnostics/machinegnostics/tree/main/tutorials
- Library source: https://github.com/MachineGnostics/machinegnostics
- Book labs (one per chapter, runnable in Colab): https://github.com/nirmalparmarphd/machinegnostics-book-lab
- Contact for questions the plugin does not cover: info@machinegnostics.com

## Scope

This plugin performs the analysis only. It computes gnostic and statistical results from the data you supply. What those results mean for your process, product or decision is for a subject matter expert to judge. The plugin does not replace domain expertise or professional review, particularly in medicine, engineering, finance and other regulated fields.

## Development notes

- Test folders and test data are kept out of the repository (see `.gitignore`) and out of the package. They are used to test the plugin, not as plugin content.
