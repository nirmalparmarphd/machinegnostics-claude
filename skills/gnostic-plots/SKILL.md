---
name: gnostic-plots
description: Use this skill whenever the user asks what to plot for a Machine Gnostics analysis, how to plot a gnostic result, how to read a gnostic plot, or needs a figure for a report. Other gnostic skills call it to choose plots. It uses the library's own plot methods and a fixed legend, and gives each plot a plain-language reading guide.
---

# Gnostic plots

Choose the plot that answers the question in front of the user. Use the library's own plot methods where they exist. Give every plot a reading guide written for someone new to the theory.

## Choosing a plot

Pick by the question, not by chart type.

| Question | Plot | Source |
|---|---|---|
| What shape do the readings have? | Distribution function and density | `EGDF.plot()` |
| Do the readings come from one process? | Density with its peaks | `DataHomogeneity.plot()` |
| Does the spread change with level? | Spread across levels, shown only when heteroscedastic | `DataScedasticity` output, plotted by this skill |
| Which readings are unusual? | Flagged readings on the distribution | `DataMembership.plot()` |
| How much does each reading count? | Weight per reading | Bar chart, this skill |
| Does a model follow the structure? | Fit with residuals | Matplotlib, this skill |
| How do the two lenses compare? | Side-by-side fits and predictions | Matplotlib, this skill |
| How far do readings lie from the centre? | Intervals and bounds | `DataIntervals.plot()`, `IntervalAnalysis.plot()` |

## Legend standard

Library plots already use this legend by default, so leave their styling alone. It follows the book's Chapter 8 legend, and a reader who learns it once can read every plot.

- Blue curve and dots: the fitted distribution function (EGDF, ELDF, QGDF or QLDF), one dot per reading.
- Red curve and dots: the density, read on the right axis.
- Cyan squares: the Kolmogorov–Smirnov points that the fit targets.
- Green solid line: the lower data bound.
- Orange solid line: the upper data bound.
- Purple and brown dashed lines: the lower and upper probable bounds, when they fall in the plotted range.
- Shaded bands: the regions between the data bounds and the probable bounds.
- Magenta dash-dotted line: the location Z0.

Write the value of each bound and of Z0 in the legend, as the library does.

## Procedure

1. State the question the plot answers, in one sentence, before making it.
2. Call the library's plot method. Use the matplotlib fallback only when no method exists for what is needed.
3. Label axes with units. Put the conclusion in the title.
4. Use the library's default plot style. Do not restyle library plots: no custom colours, fonts or rcParams. The report theme applies only to the report's text and layout, never to the figures.
5. Save each plot as a PNG at 150 dpi, so it can be embedded in the report.
6. Write the reading guide: what the axes mean, what to look for, and what it means for this dataset.

## Rules

- Do not add a plot that does not answer a question the user asked or the report needs.
- Do not claim a feature you have not checked in the numbers.
- Scale parameters belong with their function. Compare them only within the same kind of function.
- For caption templates and details, read `references/plot-guide.md`.

## Error-bar comparison (EDA)

The error-bar comparison is a standard EDA plot. Make one for every numeric column or feature analysed in the EDA, not only when an interval is computed. It shows the uncertainty of the data at a glance.

- Draw a light grid on the value axis so the bar ends can be read.
- Put the classical 95% confidence interval of the mean on the left and the gnostic pair on the right, each at one position.

- **Small data:** show both lenses in one plot. The classical side is the 95% confidence interval of the mean only, in one column; the gnostic pair sits in another column. Draw each gnostic pair together, at one position, centred on the same Z0, with the tolerance interval nested inside the typical data interval. Label each bar with what it measures.
- **Large data:** show the classical intervals. Add the gnostic pair when the user asks for it or when the comparison matters for the decision.
- Mark that this is a custom plot. The library's own plots keep their default style.
- Caption: state which bar is the centre (mean or Z0), what each bar measures, and the observed count of readings inside each gnostic interval.
- The gnostic intervals are deterministic and can take longer to compute than the classical ones. Say so to the user before running them on a large group.
- An asymmetric gnostic bar is expected when the data is asymmetric. Read it as the shape of the data, not as an error. Say which side is wider in the caption.

