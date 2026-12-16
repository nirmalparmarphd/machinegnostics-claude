---
name: gnostic-ml
description: Use this skill when the user asks to fit, compare or evaluate a regression or classification model with Machine Gnostics, or asks whether a gnostic model handles outliers better than a standard one. It fits the gnostic and standard models on the same split, scores both on the held-out test set, and reports the difference. Clustering, forecasting and trees come later.
---

# Gnostic machine learning

Fit the gnostic model and the standard model on the same training readings. Score both on the same test readings. Report both, and explain any difference through the weights.

Use `S='auto'` for every fit in this skill, unless the user asks for a specific scale value.

## Before fitting

1. Confirm the intake stage is complete: the data context card is answered, the process is filtered, and the homogeneity check has passed. If homogeneity fails, fit each group separately or ask the user how to group the readings.
2. Confirm the split from the manager's stage 5. The test set must be held back and must not be used to choose settings.
3. Choose the model family from the question. Use regression for a number, classification for a category.

## Procedure

1. Fit the standard model (scikit-learn `LinearRegression` or `LogisticRegression`) on the training readings.
2. Fit the gnostic model from `machinegnostics.models` on the same training readings. Use `LinearRegressor` or `PolynomialRegressor` for regression, `LogisticRegressor` or `MulticlassClassifier` for classification.
3. Score both on the test readings. For regression, report R² and error. For classification, report accuracy and the confusion matrix.
4. Read the gnostic weights for the training readings. Name the three readings with the lowest weight and the three with the highest.
   - **Regressors:** read `model.weights`. These carry all rounds, as the book describes.
   - **Classifiers:** follow the book (Chapter 14.2). The weights are the latest round's normalised weights only. The installed library may not store these yet. Until the library fix is released, do not read them from `model.weights`. Instead, state in the report that the classifier weights are unavailable in this library version, and give the reason. Never report the starting values of ones as weights.
5. Run `gnostic-comparison` on the two fits. Apply the agreement tolerance agreed before fitting.
6. Run `gnostic-plots`. Use the fit-with-residuals plot for regression and the decision-boundary plot for classification.
7. Hand the results to `gnostic-report`. The test-set scores are the numbers reported. Never report a score from training readings as the result.

## Parameters

Record every setting used: degree for a polynomial, maximum iterations, tolerance, and the early-stopping option. The report needs them to reproduce the result.

## Rules

- Never tune on the test readings. Tune on the validation split only, and only when the user asks for tuning.
- A low gnostic weight is a reason to examine a reading, not to delete it.
- The book's regressors return coefficients with the intercept first. Confirm this against the installed version before writing code that reads them.
- For the details of each model, read `references/models.md`.
