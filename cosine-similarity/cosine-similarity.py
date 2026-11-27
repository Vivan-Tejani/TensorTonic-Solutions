import numpy as np
import math

def cosine_similarity(a: list, b: list) -> float:
    """
    Returns the cosine similarity as a Python float.
    """
    simil = 0.0
    numerator = np.dot(a,b)
    norm1 = 0.0
    norm2 = 0.0

    for i in range(len(a)):
        norm1 = norm1 + (a[i] ** 2)
    for i in range(len(b)):
        norm2 = norm2 + (b[i] ** 2)

    if norm1 == 0.0 or norm2 == 0.0:
        return 0.0

    norm1 = norm1 ** 0.5
    norm2 = norm2 ** 0.5
    return numerator / (norm1 * norm2)
    
    pass