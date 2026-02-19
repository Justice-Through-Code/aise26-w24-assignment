"""
Week 24 — Conformal Prediction Experiment

Run a small experiment that trains a model, adds conformal prediction
intervals, and applies a fallback decision function.

Usage:
    python research_impl/run_experiment.py
"""

import numpy as np
from sklearn.model_selection import train_test_split
from sklearn.ensemble import RandomForestRegressor
from sklearn.metrics import mean_absolute_error

# ---------------------------------------------------------------------------
# What is conformal prediction?
#
# Conformal prediction is a way to turn any model's point predictions into
# prediction *intervals* (or *sets* for classification) that come with a
# coverage guarantee. Instead of just saying "the answer is 42," it says
# "the answer is between 38 and 46, and I'm 90% sure the true value falls
# in that range." It works by looking at how wrong the model was on held-out
# calibration data and using those errors to size the intervals.
# ---------------------------------------------------------------------------

RANDOM_SEED = 42
CONFIDENCE_LEVEL = 0.9  # 90% target coverage


def generate_dataset(n_samples=500):
    """Generate a small synthetic regression dataset.

    TODO: Create a simple dataset. For example:
      - Use np.random.default_rng(RANDOM_SEED) for reproducibility
      - Generate 2-3 features (e.g., X = rng.normal(size=(n_samples, 3)))
      - Create a target with a known relationship plus noise
        (e.g., y = 3*X[:,0] - 2*X[:,1] + X[:,2] + noise)
      - Return X, y
    """
    pass


def train_model(X_train, y_train):
    """Train a simple sklearn model.

    TODO:
      - Create a RandomForestRegressor (or another model you prefer)
      - Set random_state=RANDOM_SEED for reproducibility
      - Fit on X_train, y_train
      - Return the trained model
    """
    pass


def conformal_predict(model, X_calib, y_calib, X_test):
    """Produce prediction intervals using split conformal prediction.

    TODO: Implement one of these two approaches:

    Option A — Manual split conformal (recommended for learning):
      1. Get predictions on the calibration set: y_hat_calib = model.predict(X_calib)
      2. Compute residuals: residuals = np.abs(y_calib - y_hat_calib)
      3. Find the quantile: q = np.quantile(residuals, CONFIDENCE_LEVEL)
      4. Get predictions on test set: y_hat_test = model.predict(X_test)
      5. Return lower bounds (y_hat_test - q) and upper bounds (y_hat_test + q)

    Option B — Use MAPIE (quicker, more features):
      from mapie.regression import MapieRegressor
      mapie = MapieRegressor(model, method="naive", cv="prefit")
      mapie.fit(X_calib, y_calib)
      y_pred, y_intervals = mapie.predict(X_test, alpha=1 - CONFIDENCE_LEVEL)
      Return y_pred, y_intervals

    Either approach is fine. Return: (predictions, lower_bounds, upper_bounds)
    """
    pass


def fallback_decision(predictions, lower_bounds, upper_bounds, max_interval_width=None):
    """Decide which predictions to trust and which to send to fallback.

    TODO:
      - Compute interval widths: upper_bounds - lower_bounds
      - If max_interval_width is None, set a reasonable default
        (e.g., median width * 2, or a domain-specific threshold)
      - For each prediction, mark it as "trusted" if the interval is
        narrow enough, or "fallback" if it's too wide
      - Return a boolean array (True = trusted, False = needs fallback)
    """
    pass


def main():
    print("=" * 50)
    print("Week 24 — Conformal Prediction Experiment")
    print("=" * 50)

    # TODO: Uncomment and complete once you've filled in the functions above.

    # Step 1: Generate data
    # X, y = generate_dataset()
    # print(f"\nDataset: {X.shape[0]} samples, {X.shape[1]} features")

    # Step 2: Three-way split — train / calibration / test
    # X_train, X_temp, y_train, y_temp = train_test_split(
    #     X, y, test_size=0.4, random_state=RANDOM_SEED
    # )
    # X_calib, X_test, y_calib, y_test = train_test_split(
    #     X_temp, y_temp, test_size=0.5, random_state=RANDOM_SEED
    # )
    # print(f"Train: {len(X_train)}, Calibration: {len(X_calib)}, Test: {len(X_test)}")

    # Step 3: Train model
    # model = train_model(X_train, y_train)

    # Step 4: Conformal prediction
    # predictions, lower, upper = conformal_predict(model, X_calib, y_calib, X_test)

    # Step 5: Check coverage
    # coverage = np.mean((y_test >= lower) & (y_test <= upper))
    # print(f"\nTarget coverage: {CONFIDENCE_LEVEL:.0%}")
    # print(f"Actual coverage: {coverage:.0%}")

    # Step 6: Fallback decisions
    # trusted = fallback_decision(predictions, lower, upper)
    # print(f"\nTrusted predictions: {np.sum(trusted)} / {len(trusted)}")
    # print(f"Sent to fallback: {np.sum(~trusted)} / {len(trusted)}")

    # Step 7: MAE on trusted predictions only
    # if np.any(trusted):
    #     mae = mean_absolute_error(y_test[trusted], predictions[trusted])
    #     print(f"MAE (trusted only): {mae:.4f}")

    print("\nDone! Fill in your results in research_impl/results.md")


if __name__ == "__main__":
    main()
