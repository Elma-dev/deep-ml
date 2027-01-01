import numpy as np

def compress(g: np.ndarray, v: np.ndarray) -> np.ndarray:
    """Pack v[g] into the front of a zero vector of length len(v)."""
    #result = v[g].tolist() + [0] * len((not g).sum())
    number_zeros = g.shape[-1] - g.astype(int).sum()
    return np.array(v[g].tolist() + [0]*number_zeros)
