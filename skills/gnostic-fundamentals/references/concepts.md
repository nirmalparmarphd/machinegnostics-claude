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
| Scale parameter S | Sets the resolution of the weights; lies between 0 and 2 | fitted with the function, reported with the result |
| Residual entropy | A measure of how much structure is still unexplained, used to stop the fit | reported in the model's history |

## Theory notes

- The gnostic characteristics come in two families. Estimating characteristics are bounded and describe how well a reading fits. Quantifying characteristics are unbounded and describe how much a reading departs from the fit. Use this only when the user asks for the mathematics.
- The scale parameter's useful range is between 0 and 2. Values outside it are not meaningful for the library's measures.
- A fitted distribution function can be plotted and compared with a classical fit.

## Sources for the explanation

- The OSSConf 2026 paper on Machine Gnostics, which is public. Cite it for the overview and the architecture.
- The library documentation at docs.machinegnostics.com, which is public. Cite it for usage.
- Pavel Kovanic's *Mathematical Gnostics*, the public foundation text. Cite it for the mathematical basis.
- The unpublished book by Nirmal Parmar. Do not cite it in the public plugin until it is published. Its chapter numbers may be used only in internal notes.

## Questions to ask the user

- Which dataset are you working with, and how many readings does it have?
- Do you suspect outliers, or readings from more than one process?
- Do you need the theory for a report, a teaching note, or a decision?
