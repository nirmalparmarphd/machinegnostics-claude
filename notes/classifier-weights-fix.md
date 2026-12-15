# Classifier weights: store the latest round only

Status: patch drafted and syntax-checked. Not run. Not pushed to the library repository.

## Problem

After `fit()`, the logistic and multiclass classifiers did not keep the gnostic weights. Their stored weights stayed at ones, and the history recorded ones for every round. The fitted coefficients were not affected, because each round already used only that round's factor.

## Fix

In both `base_logistic_regressor_cal.py` and `base_multiclass_classifier_cal.py`:

1. `new_weights = self.weights * gw` becomes `new_weights = gw`, so the previous round's weights are no longer multiplied in.
2. After `W = np.diag(new_weights)`, store `self.weights = new_weights / np.sum(new_weights)`.

The fitted coefficients should be unchanged, because a constant rescaling of the weights leaves weighted least squares unchanged, apart from the tiny regularisation term. The stored weights and the history now carry the latest round's normalised weights, as in the book's Chapter 14.2.

## Not changed

The regressors still multiply weights across rounds. The book describes that behaviour as intended, so it is left as is.

## Checks before merging

- Run the book's classifier lab and compare the coefficients with the current version. They should match to rounding.
- Check that `model.weights` sums to one and matches the latest history entry.
- Run the existing examples for logistic and multiclass classifiers.

## Files

- `classifier-latest-round-weights.patch`: the diff against the library at version 0.0.8. Apply it with `git apply`.
