# Quick actions: no typing for the common steps

The user should be able to run an analysis by clicking. Typing is for what only the user can say: what the decision is, what the data is about, and a value such as a tolerance. Every other step is a fixed set of choices, asked with AskUserQuestion in the online chat and as a numbered list in Claude Code.

## Rules

- Offer two to four options, never more. The recommended option comes first and is labelled "(recommended)".
- Use the same labels and order every time, so each user meets the same layout.
- Never ask for a file path or a command in the chat. When a file is needed, ask the user to attach it.
- Typed answers are asked only for the values listed in the status reference (the tolerance, the test fraction and seed, and the follow-up answers).
- Every quick action leads to the same place as a typed request. The state file records it the same way.

## Start menu (first message of a session)

1. Quick look at my data (recommended)
2. Full analysis with a report
3. Learn with a demo from the book labs
4. Compare gnostic with statistics

Choice 1 runs the quick look (below). Choice 2 asks the user to attach the file and runs the stages in order. Choice 3 runs a demo (below) and explains it with `gnostic-fundamentals`. Choice 4 uses `gnostic-comparison`.

## Quick look: first result in a few minutes

For a user who wants to see what the gnostic lens says before committing to a full analysis.

1. Ask the user to attach the file. Run `gnostic-setup` if it has not run.
2. Ask one card, at most two questions: which column holds the readings, and which column (if any) identifies the process or group. Skip a question the file answers on its own.
3. Run `gnostic-audit/scripts/audit.py` with those columns. Then record it with `status.py`: `init`, stages 0, 2 and 4 as `done`, and `--next-step "Full analysis with a report"`, and write the dashboard (`status.py html`). Show the dashboard as in `status-and-decisions.md`: its stage map shows the user the way forward.
4. Reply with the plain-language summary (see the manager's Stage 9), the error-bar plot, and a short table: readings, mean and 95% CI of the mean, Z0, the tolerance and typical data intervals, one process or not. Define each term the first time it is used.
5. Offer: Full analysis with a report (recommended); Look at another column; Explain a result in plain words.

The quick look writes no report and runs no verifier. It says so in one line: "This is a quick look. A full analysis adds the data checks, a report and an independent verification."

## Demo: the book labs

The labs of *Machine Gnostics: Small Data, Big Impact* are public at https://github.com/nirmalparmarphd/machinegnostics-book-lab (GPL-3.0). Each chapter has `examples/<chapter>/lab.py`, the output the book prints (`output.txt`), and a Colab notebook in `notebooks/`. Offer:

1. When averages lie, chapter 1 (recommended): a straight line with one bad reading, least squares against the gnostic fit
2. Gnostic data tests, chapter 9: homogeneity, scedasticity and outlier groups
3. Regression, chapter 13: gnostic weights on Anscombe's data
4. Uncertainty in a pulsating heat pipe, chapter 27: a real small-data case study

Folders: `ch01_when_averages_lie`, `ch09_gnostic_data_tests`, `ch13_regression`, `ch27_uncertainty_in_a_pulsating_heat_pipe`.

Steps:

1. Download `lab.py` and `output.txt` from `https://raw.githubusercontent.com/nirmalparmarphd/machinegnostics-book-lab/main/examples/<folder>/` into a `demo/` folder. Chapter 13 has `lab1.py` and `lab2.py` with `output1.txt` and `output2.txt`.
2. Use the installed library (the latest, from `gnostic-setup`). The labs' `output.txt` came from version 0.0.8.
3. Run the lab. Compare its printed results with `output.txt`, and say whether they match. With a newer version, a small difference is expected: show both numbers, and do not call it an error.
4. Explain the result in plain words, defining each term the first time it is used (see `gnostic-fundamentals`). End with: "Want to try this on your own data?", which leads to choice 1 of the start menu.
5. With no network, or if the run fails, give the chapter's Colab link instead: `https://colab.research.google.com/github/nirmalparmarphd/machinegnostics-book-lab/blob/main/notebooks/<folder>.ipynb`. It runs in the browser with nothing to install.

Chapter 27 downloads its data at run time, so it needs network access. Chapters 1, 9 and 13 build their own data.

## After each stage

Show the status card, then offer:

1. Continue to the next stage (recommended)
2. Show the plot for this stage
3. Explain this in plain words
4. Change a setting

Choice 4 opens only the settings for that stage. It never changes a setting the user did not name.

## Decision cards

The decisions use the fixed sets in `status-and-decisions.md`. Each card shows the question, the options, and the consequence of each in one line, so the user can choose without reading the reference.

## Report

When Stage 9 is reached:

1. Word document (recommended)
2. PDF
3. HTML page
4. Explain the verdict first

Choice 4 shows the plain-language summary and then asks again.

## Claude Code

Show the same labels as a numbered list. Ask the user to reply with the number. Accept the label as well.
