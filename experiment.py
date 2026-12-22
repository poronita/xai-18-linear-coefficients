"""Bootstrap the coefficients and count sign flips."""
import matplotlib.pyplot as plt
import numpy as np
import pandas as pd
from sklearn.datasets import load_breast_cancer
from sklearn.linear_model import LogisticRegression
from sklearn.preprocessing import StandardScaler

SEED = 59


def sign_stability(X, y, rounds=200, seed=SEED):
    rng = np.random.default_rng(seed)
    coefs = []
    for _ in range(rounds):
        i = rng.integers(0, len(y), len(y))
        Z = StandardScaler().fit_transform(X[i])
        coefs.append(LogisticRegression(C=1.0, max_iter=3000).fit(Z, y[i]).coef_[0])
    coefs = np.array(coefs)
    share_positive = (coefs > 0).mean(0)
    return coefs.mean(0), np.maximum(share_positive, 1 - share_positive)


def run():
    data = load_breast_cancer()
    mean, same = sign_stability(data.data, data.target)
    table = pd.DataFrame({"feature": data.feature_names, "mean_coef": mean, "same_sign_share": same})
    table = table.sort_values("same_sign_share")
    fig, ax = plt.subplots(figsize=(7, 4.5))
    ax.scatter(table.mean_coef, table.same_sign_share, color="#1f5fa8")
    ax.axvline(0, color="k", lw=0.7)
    ax.axhline(0.95, color="#d9531e", ls="--")
    ax.set_xlabel("mean coefficient (positive = benign)")
    ax.set_ylabel("share of bootstraps with the same sign")
    return table, fig


if __name__ == "__main__":
    from report import save

    save(*run())
