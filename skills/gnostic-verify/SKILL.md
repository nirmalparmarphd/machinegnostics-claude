---
name: gnostic-verify
description: Use this skill to check a Machine Gnostics analysis before its report is delivered. It confirms that every number traces to a run, the protocol was followed, the scale parameters and verdicts agree with their functions, and the disclaimer is present. Run it as a separate verifier for small or decision-grade analyses, and as a report-level check for large ones.
---

# Gnostic verify

Check the work before it reaches the user. The verifier reads the report, the analysis script and the output. It does not rely on the analyst's reasoning. Each check gives PASS or FAIL with a reason.

## Which tier applies

- **Separate verifier.** Run it as a separate agent when the filtered group has fewer than 500 readings, or when the report goes to a decision-maker. The agent sees the report, the script and the data. It does not see the analyst's notes. Use the plugin's `gnostic-verifier` agent where it is available (Claude Code, the desktop Code tab). Where agents do not load (claude.ai and desktop chat), run the checklist yourself as a separate pass: start from the report, the script and the data only, re-run the script, and do not rely on anything worked out earlier in the conversation. Tell the user the check was a separate pass, not a separate agent, and record that in the report.
- **Report-level check.** For larger groups, run the checks in the report-level list only. Re-compute three to five key numbers from the raw data, and confirm each number in the report appears in the script output.

Read `references/checklist.md` for the full list of checks.

## Procedure

1. Confirm the report has the library version, the process filter, the parameters with S='auto' stated, and the small-dataset warning when the group has fewer than 4 readings.
2. Confirm the protocol: the agreement tolerance was set before the comparison, the test set was scored once, and no reading was removed without a recorded decision.
3. Run the analysis script on the same data. Its printed results must match the report.
4. Check each number in the report against the script output.
5. Check the verdicts. Every verdict must state its scale parameter, and each scale parameter must be quoted with its own function. Flag any local scale outside the practical range 0.1 to 2.
6. Check the figures. The scedasticity plot appears only when the verdict is heteroscedastic. Library plots use the default style.
7. Check the classifier weights. They must not come from `model.weights` until the library stores them.
8. Check the follow-up questions. Each one raised by the analyst review is answered, or marked as open.
9. Check the scope note and the disclaimer. Both must appear.
10. Write the verdict: release, fix, or hold. Give the reason in one sentence for each FAIL.

## Rules

- A FAIL blocks release until it is fixed and re-checked.
- Do not fix the report yourself. Return the list of failures to the manager.
- Do not change the analysis to match the report. Report the mismatch.
