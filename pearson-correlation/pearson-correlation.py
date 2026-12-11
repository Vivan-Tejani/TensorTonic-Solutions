import numpy as np

def pearson_correlation(X: list) -> np.ndarray:
    return np.corrcoef(X, rowvar=False)