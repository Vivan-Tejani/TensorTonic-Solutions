import numpy as np

def dot_product(x: list, y: list) -> float:
    ans = 0.0
    size = len(x)
    for i in range (0, size):
        ans = ans + (x[i] * y[i])
    return ans
    pass