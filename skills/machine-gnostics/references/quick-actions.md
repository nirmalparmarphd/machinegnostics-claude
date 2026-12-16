# Quick actions: no typing for the common steps

The user should be able to run an analysis by clicking. Typing is for what only the user can say: what the decision is, what the data is about, and a value such as a tolerance. Every other step is a fixed set of choices, asked with AskUserQuestion in the online chat and as a numbered list in Claude Code.

## Rules

- Offer two to four options, never more. The recommended option comes first and is labelled "(recommended)".
- Use the same labels and order every time, so each user meets the same layout.
- Never ask for a file path or a command in the chat. When a file is needed, ask the user to attach it.
- Typed answers are asked only for the values listed in the status reference (the tolerance, the test fraction and seed, and the follow-up answers).
- Every quick action leads to the same place as a typed request. The state file records it the same way.

## Start menu (first message of a session)

1. Analyse my data file (recommended)
2. Check my data before analysing
3. Learn the gnostic basics
4. Compare gnostic with statistics

Choice 1 asks the user to attach the file. Choice 2 runs intake and audit only. Choice 3 uses `gnostic-fundamentals`. Choice 4 uses `gnostic-comparison`.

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
3. HTML dashboard
4. Explain the verdict first

Choice 4 shows the plain-language summary and then asks again.

## Claude Code

Show the same labels as a numbered list. Ask the user to reply with the number. Accept the label as well.
