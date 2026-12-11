import numpy as np

def calculate_eigenvalues(matrix: list) -> np.ndarray:
    matrix = np.asarray(matrix, dtype=float)
    ans = np.linalg.eigvals(matrix)
    return np.sort(ans.real)
    