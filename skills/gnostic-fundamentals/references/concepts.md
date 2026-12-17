# Gnostic concepts: plain-language reference

Each entry gives a plain meaning and the library entry point. Confirm names against the installed version.

| Concept | Plain meaning | Entry point |
|---|---|---|
| Reading | One measured value from a process | a row or value in the data |
| Gnostic weight | A reading's share of influence on the fit; weights add to one | `weights` on a fitted model |
| Residual | The gap between a reading and the fitted line or curve | computed from the fit |
| Fidelity | How well a reading fits the process, between 0 and 1 for estimation | internal to the gnostic core |
| Relevance | Which side of the fit a reading lies on, from negative to positive | internal to the gnostic core |
| EGDF | Global distribution of the readings, learned without a fixed shape | `magcal.EGDF` |
| ELDF | Local version that follows the spread at each level | `magcal.ELDF` |
| Density | The shape of the distribution; its peaks and valleys show structure | `plot()` on the fitted function |
| Homogeneity | Whether the density has one peak, meaning one process | `magcal.gdf.homogeneity.DataHomogeneity` |
| Scedasticity | Whether the spread stays the same across the range | `magcal.gdf.scedasticity.DataScedasticity` |
| Bounds of normality | The limits set by the readings' own structure | derived from the fitted EGDF |
| Local scale parameter S_local | Sets how sharply the weights fall, for each reading when `varS` is True. Practical range 0.1 to 2 | computed by ELDF (and QLDF); the floor is `minimum_varS` |
| Global scale parameter S_global | One scale for the whole sample. EGDF shows it; ELDF computes it as well, next to S_local. Quote it with the function that produced it | shown by EGDF; computed by ELDF |
| Residual entropy | A measure of how much structure is still unexplained, used to stop the fit | reported in the model's history |

## Theory notes

- The gnostic characteristics come in two families. Estimating characteristics are bounded and describe how well a reading fits. Quantifying characteristics are unbounded and describe how much a reading departs from the fit. Use this only when the user asks for the mathematics.
- S_local drives the weights of ELDF and QLDF. Its practical range is 0.1 to 2. Flag any value outside that range in a report.
- S_global is shown by EGDF and computed by ELDF. Compare scale parameters only within the same kind of function.
- A fitted distribution function can be plotted and compared with a classical fit.

## Sources for the explanation

- The OSSConf 2026 paper on Machine Gnostics, which is public. Cite it for the overview and the architecture.
- The library documentation at docs.machinegnostics.com, which is public. Cite it for usage.
- Pavel Kovanic's *Mathematical Gnostics*, the public foundation text. Cite it for the mathematical basis.
- The book labs of *Machine Gnostics: Small Data, Big Impact* by Nirmal Parmar, public at https://github.com/nirmalparmarphd/machinegnostics-book-lab. Cite a chapter's lab or notebook by its link when a worked example helps. Do not quote the book's text until the book is published.

## Questions to ask the user

- Which dataset are you working with, and how many readings does it have?
- Do you suspect outliers, or readings from more than one process?
- Do you need the theory for a report, a teaching note, or a decision?

## Intervals and uncertainty (user guidance)

- **Z0** is the gnostic mean. It is estimated deterministically from the probability model, so it has no confidence interval of its own.
- **Z0 tolerance interval** (`Z0L` to `Z0U`): the sensitivity of the centre. For repeated experiments it is used as the uncertainty of the centre, in the same role a confidence interval plays for instrument uncertainty. The library states no probability level for it, so do not describe it as a 95% or 100% probability interval.
- **Typical data interval** (`ZL` to `ZU`): the range the readings occupy. Report the observed count of readings inside it.
- The pair always shares Z0 and nests: ZL < Z0L < Z0 < Z0U < ZU.
- The classical counterpart of the uncertainty is the 95% confidence interval of the mean. Show it beside the gnostic pair.

## Asymmetry is not an error (user guidance)

- A gnostic distribution function is not required to be symmetric like the normal distribution. It takes the shape of the data set's structure and nature.
- A gnostic interval pair can therefore be asymmetric around Z0. An asymmetric error bar is not a sign that the gnostic result is wrong. It shows the nature of the data: for example, readings that cluster more tightly on one side of the centre.
- When an error bar is asymmetric, say so plainly in the report, describe which side is wider and what that means for the data, and do not correct or symmetrise it.
- If the user asks why a bar is asymmetric, answer from the data's structure, not from a symmetric-model assumption.

## Constant or variable scale: homoscedastic or heteroscedastic

- `ELDF` with `varS=True` gives each reading its own scale parameter. No reading goes below `minimum_varS` (default 0.1). With `varS=False`, every reading uses one constant scale.
- If the variable scale is the same for every reading, the data is homoscedastic. If the scale differs between readings, the data is heteroscedastic.
- Each reading keeps its own value. Do not force one scale on all readings, and do not transform the data to make the scale constant. Both count as violating the data.
- The book's advice: decide between the two by checking which version gives the better fit, and let the data decide. The `EGDF` function also makes an automatic choice of this setting.
- The report states which version was used, the minimum scale, and the reason.

