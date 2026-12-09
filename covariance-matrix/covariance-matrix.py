import numpy as np

def covariance_matrix(X: list) -> np.ndarray:
    X = np.asarray(X)
    X = X - np.mean(X, axis = 0)
    X_t = np.transpose(X)
    ans = (np.dot(X_t, X)) / (X.shape[0] - 1)
    return ans