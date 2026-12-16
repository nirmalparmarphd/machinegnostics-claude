# Intake rules

## Step A: Identify the process first

## Small data: pair every confidence interval

Sample size for interval analysis:
- **5 or more readings:** run the interval analysis and report it normally.
- **4 readings:** run it, and state in the report that the sample is at the minimum.
- **Fewer than 4 readings:** the analysis and the models still run. Warn the user, in the chat and in the report, that the data is far too small and that the results may not be reliable, because they may not convey the collective nature of the process. Mark every result from such a group as unreliable.

When the group is small, every confidence interval in the exploratory analysis is calculated together with the gnostic interval analysis (`IntervalAnalysis`). The gnostic analysis always returns a pair: the Z0 tolerance interval and the typical data interval. Report both beside the classical intervals, and never report a classical interval without its gnostic pair.

## Mixed conditions: ask before pooling

When a file holds many distinct conditions together (for example many products, lines, sites, operating ranges or test setups that all sit in one table), do not pool them and do not pick one silently. Stop and ask the user a clarification card first:

- Which conditions the question covers, and whether each one is analysed on its own.
- Which columns identify a condition, and which combinations the user wants to see.
- Whether to analyse one condition as an end-to-end test, or all of them.

Only proceed when the user has answered. Record the answers in the report's setup section.

Before any size test, find out what each reading describes. Many datasets pool several processes, production lines, sites or conditions. Judge size per process, not for the whole file.

1. Name the subject or process each reading belongs to. Ask the user if the column that identifies it is not obvious.
2. Filter to the process the question is about. Record the filter.
3. Run the size test on the filtered group. If the question covers several processes, run it on each group and report them separately.

A file of 500,000 rows can hold 40 readings of one process. The process is the unit of decision, so the process is what gets classified.

## Step A0: Data context card on every upload

On every upload, before writing any analysis code, create a data context card. This is required even for simple files, because the same numbers can mean different things depending on what produced them. The answers decide which code is written and how.

Ask about:

1. **Subject.** What is the data about, and what decision will it support?
2. **How it was produced.** Was it measured in a repeated experiment, recorded from a live process, collected by survey, or assembled from several sources?
3. **Columns.** What does each column measure, and in what unit?
4. **Process.** Which column or value identifies the process, line, site or condition each reading came from?
5. **Scope.** Which process or subset does the question concern?

If the user has already given any of these in the request, skip that item. Do not ask the same thing twice.

The card has at most four questions, so split it into a second card when needed.

Do not write analysis code for a column whose meaning is still unknown.

Use the AskUserQuestion tool. Group the questions into one card of up to four questions, and ask the rest in a follow-up card. Each question should cover one of these:

1. **Columns.** What does each column measure, and in what unit?
2. **Process.** Which column or value identifies the process, line or site each reading came from?
3. **Scope.** Which process or subset does the question concern?
4. **Collection.** How were the readings taken: repeated under the same conditions, or from a live system?

Where a column's meaning is obvious, skip that question. Do not write analysis code for a column whose meaning is still unknown.

## Step B: Small or big, two checks

A problem is **small** when either of these holds for the filtered group.

1. **Statistical threshold.** Count the readings that a confidence interval of the mean needs, for the precision the decision requires:

   n = (1.96 × σ / margin)²

   With margin = σ/10, this gives about 385 readings (the book's lab gives 385). With margin = σ/4, about 62 readings. Use the margin the user states. If none is stated, use σ/4 and ask the user to confirm when the decision depends on it.

   This check assumes the readings can be repeated under the same conditions. If they can't be repeated, the confidence-interval count does not apply.

2. **Influence check.** Remove each reading in turn, refit, and see whether the conclusion changes. If one reading changes it, the problem is small regardless of the count.

A problem is **big** when neither check flags it and the readings are repeatable.

### Repeatable process readings

The user has said a gnostic analysis can work with about four to five readings from one repeated process. The book's own early-signal figure is about ten readings (Chapter 3.8). Until these are reconciled, the plugin should state the minimum it used and cite its source in the report. Do not present a single minimum as a settled figure.

## Step C: Sandbox or local

This decides where the work runs. It does not decide small or big.

- **Sandbox:** up to about 10,000 rows and 50 columns, and no deep learning.
- **Local script:** larger files, or any deep learning work.

Check these limits against the environment before relying on them.

## Step D: Verification tier

- **Separate verifier:** run it when the filtered group has fewer than 500 readings, or when the report goes to a decision-maker. The user can flag a report as decision-grade in the request.
- **Report-level check:** for groups of 500 or more readings, re-compute three to five key numbers from the raw data, and confirm every number in the report traces to a line of output.

The 500-reading threshold sits above the 385-reading statistical count, so the verifier runs at the point where the statistics are most likely to be reliable.

## Per-stage checks

- Readings with an unknown collection method are flagged in the report.
- A forecast keeps time order when it splits the data.
- The test set is scored once, after every choice is final.
- No reading is removed without the user's written choice.

## Practical note for the report

Real projects often need more readings than the lab examples. Confirm the precision target with the people who own the decision before relying on the minimum shown here.
