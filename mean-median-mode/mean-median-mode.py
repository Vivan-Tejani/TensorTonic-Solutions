from collections import Counter
from statistics import mode
import numpy as np

def mean_median_mode(x: list) -> dict:
    mean = float(np.mean(x))
    median = float(np.median(x))
    Mode = mode(x)

    return {"mean": mean, "median": median, "mode": Mode}
    