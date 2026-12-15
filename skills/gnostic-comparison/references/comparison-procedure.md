# Comparison procedure reference

## Lens definitions

| Feature | Statistical lens | Gnostic lens |
|---|---|---|
| Starting point | A probability model behind the data | Each reading as the record of an event |
| Assumptions | Distributional, and large-sample | None of that kind |
| Where reasoning lives | Large or infinite samples | The single reading and a finite collection |
| Treatment of readings | Equal, apart from squared residual | Weighted by its own error |
| Odd readings | Squared residual can pull the line | Weight falls as the reading fits the process less well |

## Calculation

- Statistical fit: `numpy.polyfit(x, y, 1)` returns slope first, then intercept.
- Gnostic fit: `magcal`-based `models.LinearRegressor`. Check the order of `coefficients` (intercept first, then slope in the lab) and the location of the weights (`model.params[-1]["weights"]` in the lab) against the installed version before use.
- Both fits use the same training readings. Predictions are scored on the same test readings.

## Measures to report

- Fitted slope and intercept, for each lens.
- Prediction at a stated point, and the true or expected value if known.
- Test-set metrics (R², error) for each lens.
- Gnostic weights, with the three readings that carry the most and the least influence.

## Influence check, statistical lens

Remove each reading in turn, refit, and record the change in the slope. Report the reading whose removal moves the slope most.

## Reporting the difference

State the difference in the units of the answer, and say whether it is within the tolerance. Explain in one sentence which readings drive any gap.
