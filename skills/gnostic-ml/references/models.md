# Models reference

Each entry follows the book's six-part layout: basic model, gnostic core, the mathematics in brief, when to use it, a basic example, and the sample outcome. Confirm class names and arguments against the installed version before writing code.

## Regression: LinearRegressor, PolynomialRegressor

1. **Basic model.** A response as a straight line (or polynomial) in the input.
2. **Gnostic core.** Iterated weighted least squares. The first iteration is ordinary least squares. Each later iteration reweights each reading by its fidelity to the current fit, normalised to sum to one.
3. **Mathematics in brief.** Weighted least squares minimises the sum of weight times squared residual. The weights update from the residuals, and the update repeats until the fit settles.
4. **When to use it.** A smooth line or curve, with a few readings that do not belong to the trend, such as sensor spikes or transcription errors. Less useful when the sample is so small that one bad reading moves any line.
5. **Basic example.** Fit a line with a few planted spikes, and compare the slope and intercept of the standard and gnostic fits with the true values. Use Anscombe's quartet for a second case.
6. **Sample outcome.** The gnostic slope stays close to the true value when the planted readings are present. The standard slope moves towards them.

Notes:
- The gnostic fit starts from the standard fit and moves away from it only as far as the readings ask.
- Coefficients come back intercept first. The NumPy order is the reverse, so check before comparing.

## Classification: LogisticRegressor, MulticlassClassifier

1. **Basic model.** A score for each reading from its features, turned into a probability by the logistic function. A reading is assigned to class 1 when its probability exceeds 0.5.
2. **Gnostic core.** The score is refitted by weighted least squares in each iteration. A reading far from its class receives a small weight, so faulty readings move the decision boundary less.
3. **Mathematics in brief.** Each iteration solves a weighted least-squares problem for the coefficients. The multiclass version uses one score per class and assigns each reading to the class with the highest probability.
4. **When to use it.** Classes separated by a line or smooth curve, with training readings that may include faulty measurements. Less useful when the classes are themselves mixtures of processes; check homogeneity first.
5. **Basic example.** Two classes, with four faulty readings planted in class 0 training data. Fit both classifiers on the same training readings, and score both on a clean test set.
6. **Sample outcome.** The standard boundary turns to cut through class 1. The gnostic boundary stays between the classes.

Notes:
- **Discrepancy to resolve.** The book (Chapter 14.2) says that in version 0.0.8 the classifiers apply only the current iteration's weight, while the regressors multiply over all iterations. The source in the repo, at the 0.0.8 version tag, multiplies the previous weights in both the regressor and the logistic classifier. Do not describe the difference between the two families in a report until this is resolved with the library author. Record the installed version and state that the behaviour was checked against the source.
- Always score on readings the model has not seen.

## Metrics to report

- Regression: R² and mean squared error on the test readings, for each model.
- Classification: accuracy, and the confusion matrix, on the test readings.
- Both: the gnostic weights of the training readings, with the lowest and highest named.
