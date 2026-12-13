import numpy as np

def t_test_one_sample(x: list, mu0: float) -> float:
    x = np.asarray(x, dtype=float)
    s = 0.0
    x_bar = np.mean(x)

    for i in range(0, len(x)):
        s = s + ((x[i] - x_bar) ** 2)

    s = np.sqrt(s / (len(x) - 1))
    if s == 0 and x_bar == mu0:
        return 0
    elif s == 0 and x_bar > mu0:
        return float("inf")
    elif s == 0 and x_bar < mu0:
        return float("-inf")

    t = (x_bar - mu0) / (s / (np.sqrt(len(x))))
    return t