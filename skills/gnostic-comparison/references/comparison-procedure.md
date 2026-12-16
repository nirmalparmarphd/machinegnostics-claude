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

- Statistical fit: scikit-learn `LinearRegression`. The script stores its coefficients intercept first, the same order as the library.
- Gnostic fit: `machinegnostics.models.LinearRegressor`. `coefficients` come back intercept first (checked against machinegnostics 0.0.8). The final weights are `model.weights`, the normalised weights of the last iteration. Per-iteration weights are in `model._history` when `history=True`.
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
