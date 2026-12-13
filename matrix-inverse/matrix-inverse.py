import numpy as np

def matrix_inverse(A: list) -> np.ndarray | None:
    try:
        return np.linalg.inv(A)
    except Exception as e:
        return None