---
name: gnostic-report
description: Use this skill to write the result of any Machine Gnostics analysis as a report, and whenever the user asks for a report, summary, write-up or results document. This is the default output for the plugin, in a gnostic theme with a plain-language reading guide and a scope note.
---

# Gnostic report

Every analysis ends with a report in this format, unless the user asks for another. Use the same structure each time, so results from different datasets can be compared.

## Theme

- Light theme by default. Switch to dark only when the user asks for it in their request.
- Primary colour: teal `#009688`. Accent: cyan `#00BCD4`. Highlight for flagged readings: gold `#F3B53A`. Headings: deep teal `#144C62`.
- Heading font: Space Grotesk. Body font: system sans-serif.
- Use the logo at the top of the report. The logo file is `docs/images/logo-square.svg` in the library repo. Confirm with the owner before bundling it in the plugin.
- See `references/theme.md` for the full palette and the dark-theme values.

## Report structure

1. **Question.** One or two sentences: what the user wanted to know, and the data used.
2. **Setup.** Library version, Python version, every parameter (with S='auto' stated), the process filter, data size, and every preprocessing step. If the group has fewer than 4 readings, include the small-dataset warning.
3. **What the gnostic lens says.** Three to five sentences, written for a reader new to gnostic analysis. Say whether the readings form one process, how the spread behaves, where the typical value (Z0) and the typical range sit, and what the user should decide next. Do not use a term before it is defined.
4. **Data audit.** Homogeneity result with its scale parameter. Scedasticity plot and verdict, showing the plot only when the data is heteroscedastic. Flagged readings with index, value and weight, always. Any flagged reading that changes a verdict appears in a highlighted block with the reason it matters.
5. **Gnostic perspective.** What the weights and distribution show about the structure of the data. For small data, include the paired gnostic interval analysis: a table with the Z0 tolerance interval and the typical data interval, each beside its classical 95% interval, and a sentence on where they agree or differ.
6. **Model result,** if a model was fitted. Gnostic and classical metrics side by side.
7. **Classical comparison.** Where the two views agree and where they differ, and why. Use `gnostic-comparison`.
8. **Plots.** Each plot with a plain-language reading guide: what the axes mean, what to look for, and what it means here.
9. **Verdict.** The answer to the question, stated plainly, with the confidence the data supports.
10. **Impact.** What the verdict could change in the process, decision or product, written for a subject matter expert.
11. **Limitations.** Small samples, assumptions still present, and anything the library did not compute.
12. **Next step.** One concrete suggestion.
13. **Scope of this analysis.** The disclaimer below. It appears on every report.

## Scope note (required, last section)

> **Scope of this analysis.** This plugin performs the analysis only. It computes gnostic and statistical results from the data you supplied, using the library version and parameters stated above. What these results mean for your process, product or decision is for a subject matter expert to judge. The plugin does not replace domain expertise or professional review, particularly in medicine, engineering, finance and other regulated fields.

## Writing rules

- Lead with the answer in the first paragraph.
- Use plain language. Define every gnostic term the first time it appears.
- Every number comes from a run. Never estimate a number and label it as computed.
- Keep numbers to a precision the data supports.
- Put reproduction code in an appendix, not in the body.
- Title the document as a gnostic-format report.
- Include a short note that real projects often need more readings than the lab examples, and that the precision target should be confirmed with the people who own the decision.

## Delivery

1. Choose the output format:
   - No format named: create the report as a Docs artifact. It can be exported to Word, PDF or Google Docs.
   - The user names a format: deliver that format. Supported: Docs (editable), PDF (fixed layout for printing or sending), and HTML dashboard (interactive, with the plots and tables).
   - The user asks to convert an existing report to another format: convert it and keep the same numbers and structure.
   - Light theme by default, always. Use the dark theme only when the user asks for it.
   - If the format is not clear and it changes the work (for example, a dashboard needs more time), ask the user in a question card before building.
2. Generate a separate Python script, `analysis_<name>.py`, from `references/script-template.py`. It reproduces every number and plot in the report, so a user can copy it and run it locally.
3. Fill in the placeholders: library version, process filter, scale parameters, and the value column. Remove any branch the analysis does not use.
4. Run the script in the sandbox before delivery, on the same data. Its printed results must match the report. If they do not, fix the script or the report and run again.
5. Deliver the script with the report. Include the plots folder, and state the install command in a comment at the top of the script.
6. Leave library plots in their default style, in the report and in the script. Only the report's text and layout use the theme.

## Formats

See `references/formats.md`. The default is Docs. Word and HTML are built with pandoc from the same markdown source, and were tested on a sample report.
