# Intake rules

Run these steps in order on every upload.

## Step A0: Data context card

Before writing any analysis code, ask what the data is. The same numbers can mean different things depending on what produced them, and the answers decide which code is written.

Use AskUserQuestion: one card of up to four questions, and a second card only if needed. Skip any item the user has already answered, and never ask the same thing twice.

1. **Columns.** What does each column measure, and in what unit?
2. **Process.** Which column or value identifies the process, line, site or condition each reading came from?
3. **Scope.** Which process or subset does the question concern, and what decision will it support?
4. **Collection.** How were the readings taken: repeated under the same conditions, recorded from a live process, collected by survey, or assembled from several sources?

Where a column's meaning is obvious, skip that question. Do not write analysis code for a column whose meaning is still unknown.

## Step A: Identify the process

Judge everything per process, not for the whole file. Many files pool several processes, lines, sites or conditions. A file of 500,000 rows can hold 40 readings of one process, and the process is the unit of decision.

1. Name the process each reading belongs to. Ask if the identifying column is not obvious.
2. Filter to the process the question is about. Record the filter.
3. If the question covers several processes, run every later step on each group and report them separately.

**Mixed conditions: ask before pooling.** When a file holds many distinct conditions (products, lines, sites, operating ranges, test setups), do not pool them and do not pick one silently. Ask the `mixed_conditions` decision (see `status-and-decisions.md`): which conditions the question covers, which columns identify a condition, and whether to analyse one condition first or all of them. Record the answers in the report's setup section.

## Step B: Small or big

A problem is **small** when either check holds for the filtered group.

1. **Statistical count.** The readings a confidence interval of the mean needs, for the precision the decision requires:

   n = (1.96 × σ / margin)²

   With margin = σ/10 this gives about 385 readings; with margin = σ/4, about 62. Use the margin the user states. If none is stated, use σ/4 and ask the user to confirm when the decision depends on it. This count assumes the readings can be repeated under the same conditions; if they cannot, it does not apply.

2. **Influence check.** Remove each reading in turn, refit, and see whether the conclusion changes. If one reading changes it, the problem is small regardless of the count.

A problem is **big** when neither check flags it and the readings are repeatable.

**Small-dataset warning.** When a group has fewer than 4 readings, the analysis and the models still run, but the chat and the report say in plain words that the dataset is too small (fewer than 4 data points) and that the results may not be reliable.

## Step C: Sandbox or local

This decides where the work runs, not whether the problem is small.

- **Sandbox:** up to about 10,000 rows and 50 columns, and no deep learning.
- **Local script:** larger files, or any deep learning work.

Check these limits against the environment before relying on them.

## Step D: Verification tier

- **Separate verifier:** when the filtered group has fewer than 500 readings, or when the report goes to a decision-maker. The user can flag a report as decision-grade in the request.
- **Report-level check:** for groups of 500 or more readings, re-compute three to five key numbers from the raw data, and confirm every number in the report traces to a line of output.

## Per-stage checks

- Readings with an unknown collection method are flagged in the report.
- A forecast keeps time order when it splits the data.
- The test set is scored once, after every choice is final.
- No reading is removed without the user's written choice.

## Practical note for the report

Real projects often need more readings than the worked examples. Confirm the precision target with the people who own the decision before relying on the minimum shown here.
