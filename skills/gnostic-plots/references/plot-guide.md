# Plot guide

Each entry gives the axes, what to look for, and a caption template. Fill in the values from the run. Do not copy the example wording.

## 1. Distribution function (EGDF, ELDF, QGDF, QLDF)

- **Axes:** data value (x), cumulative probability (y). Density on the right axis.
- **Look for:** a smooth rise. Flat sections mark gaps. Steep sections mark dense readings.
- **Caption:** "The fitted distribution of the readings, with the lower and upper data bounds at {DLB} and {DUB}. The scale parameter is {S}."

## 2. Homogeneity (density with peaks)

- **Axes:** data value (x), density (y).
- **Look for:** one peak means one process. A second peak, or a U-shape, means mixed sources.
- **Caption:** "{num_maxima} peak(s) at scale parameter {S}. {Homogeneous / Not homogeneous}."

## 3. Scedasticity (only when heteroscedastic)

- **Axes:** measurement level (x), local scale parameter (y).
- **Look for:** a flat line means constant spread. A line that climbs or falls means spread changes with level.
- **Caption:** "The scale parameter changes with level, so the spread is not constant. A single scale would under-weight readings in the noisy region."

## 4. Unusual readings

- **Axes:** data value (x), distribution function or density (y).
- **Look for:** the readings with the lowest fidelity, and the readings outside the typical data interval.
- **Caption:** "{n} reading(s) to examine, at values {list}, with fidelity {fidelity}. They are kept."

## 5. Weight per reading

- **Axes:** reading number (x), gnostic weight (y).
- **Look for:** near-zero weights mark readings far from the pattern the fit follows. A low weight is a prompt to examine the reading, not a verdict on it.
- **Caption:** "Weights add up to one. Readings {list} carry the least weight. Examine them before deciding anything about them."

## 6. Fit with residuals

- **Panel 1:** readings, the gnostic fit, and the statistical fit on the same axes.
- **Panel 2:** residuals against fitted values.
- **Look for:** residuals with no pattern. A curve in the residuals means the model misses the shape.
- **Caption:** "The gnostic fit and the statistical fit on the same readings. Residuals show {no pattern / a pattern}."

## 7. Side-by-side comparison

- **Layout:** one bar or point per measure (slope, prediction), one colour per lens, on the same axes.
- **Look for:** where the two differ by more than the agreed tolerance.
- **Caption:** "The two lenses on the same readings. The gap in {measure} is {value}, against a tolerance of {tolerance}."

## 8. Convergence

- **Axes:** iteration (x), loss (y).
- **Look for:** a curve that levels off. A curve still falling at the end means the fit has not settled.
- **Caption:** "Loss levels off by iteration {n}. The fit is stable."

## Style checklist

- One message per plot, stated in the title.
- Units on both axes.
- Same colour for the same method across all plots in one report.
- A legend only when there is more than one series.
- PNG at 150 dpi, named after the question it answers.
