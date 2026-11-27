import numpy as np

def matrix_transpose(A: list) -> np.ndarray:
    A = np.array(A)
    n, m = A.shape

    T = np.zeros((m, n))
    for i in range (n):
        for j in range (m):
            T[j, i] = A[i, j]
    
    return T