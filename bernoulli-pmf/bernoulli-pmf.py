import numpy as np

def bernoulli_pmf_and_moments(x: list, p: float) -> dict:
    ans = []
    ans2 = {}
    for i in x:
        if i == 0:
            ans.append(1-p)
        else:
            ans.append(p)

    var = p * (1-p)

    ans2 = {
        "pmf": ans,
        "mean": p,
        "variance": var
    }
    return ans2    