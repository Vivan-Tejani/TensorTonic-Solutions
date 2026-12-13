import numpy as np

def matrix_inverse(A: list) -> np.ndarray | None:
    A = np.asarray(A, dtype=float)
    n = A.shape[0]
    M = np.hstack([A, np.eye(n)])

    for c in range(n):
        p = c + np.argmax(np.abs(M[c:, c]))
        if M[p, c] < 1e-12:
            return None
        if p != c:
            M[[c, p]] = M[[p, c]]  #used double brackets here becuase we wanted to swap the entire rows and not just one element

        M[c] /= M[c, c]

        for r in range(n):
            if r != c:
                M[r] -= M[r, c] * M[c]

    return M[:, n:]
    