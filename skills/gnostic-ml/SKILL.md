---
name: gnostic-ml
description: Use this skill when the user asks to fit, compare or evaluate a model with Machine Gnostics (regression, classification, decision trees, random forests, boosting, clustering or forecasting), or asks whether a gnostic model handles outliers better than a standard one. It fits the gnostic and standard models on the same split, scores both on the held-out test set, and reports the difference.
---

# Gnostic machine learning

Fit the gnostic model and the standard model on the same training readings. Score both on the same test readings. Report both, and explain any difference through the weights.

Use `scale='auto'` for every model in this skill, unless the user asks for a specific scale value. The model classes name this argument `scale`; `S` is the name used in the EGDF and ELDF functions.

## Which model

| Question | Model | How it runs |
|---|---|---|
| A number from inputs, a straight line or curve | `LinearRegressor`, `PolynomialRegressor` | `ml_compare.py --task regression` |
| A category from inputs, linear boundary | `LogisticRegressor`, `MulticlassClassifier` | `ml_compare.py --task classification` |
| Non-linear pattern, number or category | `GnosticDecisionTree*`, `GnosticRandomForest*`, `GnosticBoosting*` | `ml_compare.py --model tree`, `forest` or `boosting` |
| Groups in the readings, number given or not | `KMeansClustering`, `GnosticLocalClustering` | recipe in `references/models.md` |
| The next values of a series | `AutoRegressor`, `ARIMA`, `SARIMA` | recipe in `references/models.md` |

Start with the simplest model that answers the question. For trees, forests and boosting, the standard model is the same model with `gnostic_weights=False`, so the comparison isolates what the gnostic weights change.

## Before fitting

1. Confirm the intake stage is complete: the data context card is answered, the process is filtered, and the homogeneity check has passed. If homogeneity fails, fit each group separately or ask the user how to group the readings.
2. Confirm the split from the manager's stage 5. The test set must be held back and must not be used to choose settings.
3. Choose the model family from the question. Use regression for a number, classification for a category.
4. Ask the user for the test fraction, the random seed and the agreement tolerance. Do not choose them yourself. The fit uses them as given.

## Procedure

1. Run `scripts/ml_compare.py` with the user's test fraction, seed and tolerance, and `--model` for trees, forests or boosting. For clustering and forecasting, follow the recipe in `references/models.md` instead, and keep the same rules: same data for both lenses, settings fixed before seeing results, the test readings scored once. It fits both models, prints the test scores, the weights, the influence check and the agreement table, and saves the plots and `comparison_summary.csv`. The script stops if the library's coefficient order is not intercept first.
2. Fit the standard model (scikit-learn `LinearRegression` or `LogisticRegression`) on the training readings, without regularisation.
3. Fit the gnostic model from `machinegnostics.models` on the same training readings. Use `LinearRegressor` or `PolynomialRegressor` for regression, `LogisticRegressor` for two classes or `MulticlassClassifier` for more than two. Call `fit` on the model object: it works in place and returns nothing.
4. Score both on the test readings. For regression, report R² with the same formula for both models, and the mean squared error. For classification, report accuracy and the confusion matrix.
   - Do not call `model.score()` on held-out regression readings. `LinearRegressor.score` applies the training weights to the data it is given, and it fails when the test set has a different size. Compute R² yourself, and the robust R² with `machinegnostics.metrics.robr2.robr2(y, y_pred)` and no weights, for both models.
   - `model.score()` for classifiers returns accuracy on the data given, and can be used.
5. Read the gnostic weights for the training readings. Name the three with the lowest weight and the three with the highest.
   - **Regressors:** read `model.weights`. These are the normalised weights of the last iteration. The per-iteration weights are in `model._history` when `history=True`. Do not describe the final weights as a product over all iterations: this was tested and does not hold in version 0.0.8.
   - **Classifiers:** the weights are the latest round's normalised weights only (see the chapter 14 lab, https://github.com/nirmalparmarphd/machinegnostics-book-lab/tree/main/examples/ch14_classification). In version 0.0.8 `model.weights` keeps the starting values of ones, so the script reports the weights as unavailable. State that in the report, give the reason, and never report the starting values of ones as weights.
6. Run `gnostic-comparison` on the two fits. Apply the agreement tolerance set before fitting.
7. Run `gnostic-plots`. Use the fit-with-residuals plot for regression and the decision-boundary plot for classification. The script saves both.
8. Hand the results to `gnostic-report`. The test-set scores are the numbers reported. Never report a score from training readings as the result.

## Parameters

Record every setting used. The script prints them:
- Regression: `scale='auto'`, `max_iter`, `tolerance`, `mg_loss`, `early_stopping`, and the polynomial degree if one is used. Standard model: scikit-learn `LinearRegression` with default settings.
- Classification: `scale='auto'`, `max_iter`, `tolerance`, `early_stopping`. Standard model: `LogisticRegression` with no regularisation, max_iter 5000.
- The split: test fraction, seed, and whether it was stratified.

## Rules

- Never tune on the test readings. Tune on the validation split only, and only when the user asks for tuning.
- A low gnostic weight is a reason to examine a reading, not to delete it.
- Coefficients come back intercept first. Confirm this against the installed version before comparing coefficients. The script checks it at run time.
- For the details of each model, read `references/models.md`.
