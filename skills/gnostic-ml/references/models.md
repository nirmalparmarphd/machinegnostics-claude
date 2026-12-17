# Models reference

Each entry follows the same six-part layout: basic model, gnostic core, the mathematics in brief, when to use it, a basic example, and the sample outcome. The class names, arguments and attributes below were checked against the installed version, machinegnostics 0.0.8.

## Installed interface (version 0.0.8, checked)

- `LinearRegressor(scale='auto', max_iter=100, tolerance=0.01, mg_loss='hi', early_stopping=True, history=True)`
- `PolynomialRegressor(degree=2, scale='auto', max_iter=100, tolerance=0.01, mg_loss='hi', early_stopping=True, history=True)`
- `LogisticRegressor(degree=1, max_iter=100, tolerance=0.01, early_stopping=True, scale='auto', history=True)`
- `MulticlassClassifier(degree=1, max_iter=100, tolerance=0.1, early_stopping=True, scale='auto', history=True)`
- Each has `fit(X, y)`, which works in place and returns nothing, and `predict(X)`.
- Regressors and classifiers store `coefficients` (intercept first for regression) and `weights`.
- `score(X, y)`: for classifiers, accuracy. For regression, a robust R² that applies the fitted weights to the data given, so it is valid only on the training readings.

## Regression: LinearRegressor, PolynomialRegressor

1. **Basic model.** A response as a straight line (or polynomial) in the input.
2. **Gnostic core.** Iterated weighted least squares. The first iteration is ordinary least squares. Each later iteration reweights each reading by its fidelity to the current fit, normalised to sum to one.
3. **Mathematics in brief.** Weighted least squares minimises the sum of weight times squared residual. The weights update from the residuals, and the update repeats until the fit settles.
4. **When to use it.** A smooth line or curve, with a few readings that do not belong to the trend, such as sensor spikes or transcription errors. Less useful when the sample is so small that one bad reading moves any line.
5. **Basic example.** Fit a line with a few planted spikes, and compare the slope and intercept of the standard and gnostic fits with the true values. Use Anscombe's third data set as a second case.
6. **Sample outcome.** On a line y = 2x + 1 with two planted spikes of +25, the gnostic slope is 2.01 against the true 2, and the standard slope is 1.89. The spike readings get the lowest weights. On Anscombe's third data set, the reading at x = 13 gets a weight near zero. The gnostic fit gives 4.005 + 0.345x, which matches the least-squares fit on the other ten readings (4.006 + 0.345x).

Notes:
- Coefficients come back intercept first, checked on the fit above: the intercept is the first value.
- `weights` after fitting are the normalised weights of the last iteration. Tested on the spike data: the final weights equal the last iteration's weights exactly. They are not a product over all iterations.
- Per-iteration weights are in `model._history` (a list, one entry per iteration, each with `weights`) when `history=True`. `model.params` holds one entry in version 0.0.8, so do not read the history from `params`.
- Test-set R² is computed with the same formula for both models (see the gnostic-ml skill). Do not use `LinearRegressor.score` on held-out readings.

## Classification: LogisticRegressor, MulticlassClassifier

1. **Basic model.** A score for each reading from its features, turned into a probability by the logistic function. A reading is assigned to class 1 when its probability exceeds 0.5.
2. **Gnostic core.** The score is refitted by weighted least squares in each iteration. A reading far from its class receives a small weight, so faulty readings move the decision boundary less.
3. **Mathematics in brief.** Each iteration solves a weighted least-squares problem for the coefficients. The multiclass version uses one score per class and assigns each reading to the class with the highest probability.
4. **When to use it.** Classes separated by a line or smooth curve, with training readings that may include faulty measurements. Less useful when the classes are themselves mixtures of processes; check homogeneity first.
5. **Basic example.** Two classes, with six faulty readings planted in class 0 training data. Fit both classifiers on the same training readings, and score both on a clean test set. A three-class case is also run.
6. **Sample outcome.** On the two-class lab (120 readings, seed 42, test fraction 0.3) the standard test accuracy is 88.9% and the gnostic accuracy is 94.4%. On the three-class lab both reach 97.8%. The lab's data were generated for testing and are not plugin content.

Notes:
- **Classifier weights, by design.** Each round, a reading's weight is the latest round's normalised gnostic factor. Earlier rounds are not carried forward.
- **Version 0.0.8 does not store classifier weights.** `model.weights` keeps the starting values of ones for both `LogisticRegressor` and `MulticlassClassifier`, and `params` holds no iteration history. The plugin reports classifier weights as unavailable and gives the reason in the report. `gnostic-setup`'s `verify.py` prints CHANGED when a release starts storing them; then read them from `model.weights`.
- Always score on readings the model has not seen.

## Metrics to report

- Regression: R² (the same formula for both models) and mean squared error on the test readings.
- Classification: accuracy, and the confusion matrix, on the test readings.
- Both: the gnostic weights of the training readings, with the lowest and highest named, or the statement that they are unavailable.

## Trees, forests and boosting

`GnosticDecisionTreeRegressor/Classifier`, `GnosticRandomForestRegressor/Classifier`, `GnosticBoostingRegressor/Classifier`. Each takes `gnostic_weights` (True by default), `max_depth`, `random_state`, `scale='auto'`; forests and boosting also take `n_estimators`.

- **Comparison:** the same model with `gnostic_weights=False` is the standard lens. `ml_compare.py --model tree|forest|boosting` fits both on the same split.
- **Weights:** `model.weights` holds one weight per training reading. They are not normalised to sum to one. Planted spikes get weights near zero (tested on 0.0.8).
- **Worked example:** chapter 15 lab, https://github.com/nirmalparmarphd/machinegnostics-book-lab/tree/main/examples/ch15_trees_boosting_and_forests. On a sine curve with eight spikes, the gap from the true curve (RMSE) falls from 0.462 to 0.099 for the forest and from 0.809 to 0.100 for boosting when the weights are switched on.

## Clustering (recipe, tested in the chapter 16 lab)

```python
from machinegnostics.models import KMeansClustering, GnosticLocalClustering
from sklearn.cluster import KMeans

# number of groups known: compare with scikit-learn on the same readings
std = KMeans(n_clusters=k, n_init=10, random_state=seed).fit(X)
best = None
for start in range(10):                       # ten random starts, keep the tightest
    np.random.seed(start)
    km = KMeansClustering(n_clusters=k); km.fit(X)
    c = np.asarray(km.centroids)
    inertia = np.sum(np.min(np.linalg.norm(X[:, None] - c[None], axis=2), axis=1) ** 2)
    if best is None or inertia < best[0]:
        best = (inertia, c)

# one variable, number of groups not given: scan the scale, then fix it
scan = GnosticLocalClustering(auto_S=False); scan.fit(z)        # S from 0.1 to 2.0
print(list(zip(scan.results["S"], scan.results["n_clusters"])))
local = GnosticLocalClustering(start_S=S, end_S=S, auto_S=False); local.fit(z)
labels = np.asarray(local.predict(z)).ravel().astype(int)
print(local.cluster_boundaries, np.ravel(local.centroids))
```

- Report the centres from both lenses, the group sizes, and, for the scan, the number of groups at each scale. A number of groups that holds over a wide range of S is the stable answer; say which range.
- The scan is the one place where a range of S is part of the method. The final fit states the S it used.
- Real data: chapter 31 lab (penguins), https://github.com/nirmalparmarphd/machinegnostics-book-lab/tree/main/examples/ch31_clustering_three_species_of_penguin.

## Forecasting (recipe, tested in the chapter 16 lab)

```python
from machinegnostics.models import AutoRegressor, SARIMA
train, test = y[:-h], y[-h:]                  # keep time order; the last h readings are the test
ar = AutoRegressor(lags=p); ar.fit(train)
f_gn = np.asarray(ar.predict(steps=h)).ravel()
sar = SARIMA(order=(1, 0, 0), seasonal_order=(1, 0, 0, period)); sar.fit(train)
f_sar = np.asarray(sar.predict(steps=h)).ravel()
# standard lens: least-squares autoregression with the same lags (see the chapter 16 lab), or statsmodels
```

- Never shuffle a series. The test is the last part of the series, scored once.
- Report the forecast error (RMSE) of each lens on the test readings, and plot the series with both forecasts.
- Real data: chapter 32 lab (shampoo sales), https://github.com/nirmalparmarphd/machinegnostics-book-lab/tree/main/examples/ch32_forecasting_three_years_of_shampoo_sales.
