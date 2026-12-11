import numpy as np

def pearson_correlation(X: list) -> np.ndarray:
    X = np.asarray(X, dtype=float)
    X_c = X - X.mean(axis=0)
    S = (X_c.T @ X_c) / (X_c.shape[0] - 1)
    s = np.sqrt(np.diag(S))
    return S / np.outer(s, s)
    