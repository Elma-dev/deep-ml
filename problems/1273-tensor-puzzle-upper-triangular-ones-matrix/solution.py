import numpy as np

def triu_ones(n: int) -> np.ndarray:
    """n x n upper-triangular matrix of ones (including diagonal)."""
    a = np.ones((n,n))
    for i in range(1,n):
        a[i,:i] = 0
    return a
