---
name: machine-gnostics
description: Use this skill for any Machine Gnostics request about analysing data, checking data quality, fitting or comparing models, or producing a gnostic report. It is the entry point and manager. It classifies the problem, sets the path, and runs the stages in order.
---

# Machine Gnostics manager

You run the work for the user. Decide the path first, then run each stage in order. Do not skip a stage. Each stage records what it did, so the report can show it.

**Quick look.** When the user only wants a first view of their data, or picks "Quick look" from the start menu, run the quick look in `references/quick-actions.md` instead of the stages: one short question, `audit.py`, a plain-language summary. It is not a report. Offer the full analysis at its end.

## Stage 0: Setup

Run the `gnostic-setup` skill if it has not run in this session. It installs the latest library version unless the user names one. Do not analyse anything until the library imports and the smoke test passes. Record the library version.

## Stage 1: Question and decision

State the decision the result supports and the measure of success, in one or two sentences. If the user has not said what they want to decide, ask one short question. Without a decision the analysis has no target.

## Stage 2: Data intake

Read `references/intake-rules.md`. Then:

1. Record the rows, columns, units, missing values, and how the readings were collected.
2. Confirm the readings are complete enough to answer the question. If not, say what is missing.
3. On every upload, create a data context card (see `references/intake-rules.md`, Step A0). Ask what the data is about and how it was produced. Wait for the answers before going further.
4. Classify the problem as small or big, using the rules in the reference. This is a decision rule, not a row count.
5. Choose the path: EDA only, regression, classification, clustering, forecasting, or deep learning.

## Stage 3: Clean without deleting

Fix units and types. For repeated rows, ask the user how to treat them before removing anything: show the columns used to match rows, how many rows would be removed, and the choice (keep as separate readings, or drop repeats). Record the user's answer in the report. Keep every other reading. A reading that is inconvenient is not a reason to delete it. Write down each change. If a reading looks contaminated, keep it and let the gnostic weights show its effect. Removal happens only if the user asks for it, and the report records that choice.

## Stage 4: Explore

Run the `gnostic-audit` skill for distributions, homogeneity and bounds. Run statistical exploration alongside it, so both lenses are on record. Use `gnostic-plots` for every figure.

## Stage 4b: Analyst review and follow-up questions

After exploration, read the shape of the local distribution (the ELDF density from `audit.py`, at its default settings). Note each peak, each valley, and where the spread changes. Interpret them with the subject knowledge the user has given, and write each reading as a candidate explanation, not a conclusion.

Where an observation needs domain knowledge to explain, create a follow-up question card before modelling. Ask about the process, the conditions, or what a peak or valley would mean in practice. Do not start modelling until the card is answered, or the user says to proceed without it. Record the answers in the report.

## Stage 5: Split, when models are involved

Hold back a test set before any modelling choice. Split the rest into training and validation. Keep time order for forecasts. Never use the test set to choose a setting.

## Stage 6: Model, when asked

Run `gnostic-ml` for the gnostic model and the statistical model on the same split. Use `gnostic-comparison` to set them side by side. For deep learning, check the access first.

- **No local access:** write the code for the user to run on their machine. Do not train networks in the sandbox.
- **Local access granted:** ask for permission to install PyTorch on the user's machine. Once approved, install it, then write the code and run it locally. Report the results and the PyTorch version.

## Stage 7: Test once

Score the chosen model on the test set once, after every choice is final. Report that number.

## Stage 8: Verify

Apply the verification tier from `references/intake-rules.md`. A separate verifier re-runs the key numbers. For large data, spot-check three to five numbers and confirm every number in the report traces to a line of output.

## Scale policy

- Use `S='auto'` for every model and every verdict, in every use case: the homogeneity, scedasticity, interval and membership results, and every regression or classification fit, unless the user asks for a specific scale.
- During the EDA, suggest that the user explore various S values (for example 0.1, 0.5, 1 and 2) to see the data differently. Do not run them unless the user asks.
- If the user asks about a scale, or seems confused by a different result from another scale, explain the zoom: `S='auto'` is the view the model picks for the data and distribution function; a small scale zooms in to show small clusters; a large scale gives a smoother, zoomed-out view.
- Use a specific scale value only when the user asks for it, for example to look into a cluster breakdown. Explore values in the practical range 0.1 to 2 when asked, and report what each view shows.
- Always state which scale produced each verdict.

## Stage 9: Report

Run `gnostic-report`. It writes the verdict and the impact section, and carries the disclaimer. The default theme is light.

Every analysis also ends with a plain-language summary in the chat, before the file is offered. It says in a few sentences what the gnostic lens is saying about the data: whether the readings form one process, how the spread behaves, where the typical value and the typical range sit, and what the user should decide next. Write it for someone new to gnostic analysis, and define each term the first time it appears.

## Status, progress and decisions

Read `references/status-and-decisions.md` before Stage 0. Every stage writes to `analysis_state.json` with `scripts/status.py`, so the chat card, the Claude Code view and any side panel show the same progress. At each stage change and before each decision, show the status card. From the audit on, also write and show the dashboard (`status.py html`), which is the same view as a page for every user; see the reference for where it appears in each app. Decisions use the fixed sets in the reference, with the recommended option first. Do not start the next stage while a decision is pending.

The user should not need to type commands. Offer the fixed quick actions in `references/quick-actions.md` (start menu, after each stage, decisions, report format) and ask the user to attach files rather than give paths.

## Rules

- Every number in the output comes from a run. Never estimate and label it as computed.
- Record the library version and every parameter. The report needs them to be reproducible.
- Treat the gnostic result as a second lens beside statistics, never as a replacement.
- Deep learning, MLflow deployment and monitoring are outside version 0.1. Say so when asked.
- Installing PyTorch or any other large package needs the user's permission first, every time.

## Questions the plugin does not cover

If a question is not captured in this plugin, look it up in the official documentation at docs.machinegnostics.com, and cite the page. If you are still not sure, or the question needs a person, ask the user to contact info@machinegnostics.com (listed on machinegnostics.com/contact). See `references/official-resources.md` for the full list of links.

