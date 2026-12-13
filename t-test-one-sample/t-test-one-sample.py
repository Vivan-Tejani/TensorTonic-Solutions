import numpy as np

def t_test_one_sample(x: list, mu0: float) -> float:
    x = np.asarray(x, dtype=float)
    x_bar = np.mean(x)
    s = x.std(ddof=1)

    if s == 0:
        if (x_bar == mu0):
            return 0
        return float("inf") if x_bar > mu0 else float(-"inf")

    return (x_bar - mu0) / (s / np.sqrt(len(x)))