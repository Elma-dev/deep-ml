import numpy as np

def vector_sum(a: np.ndarray):
    """Sum elements of 1-D array a without np.sum / loops."""
    # Your code here
    return np.dot(a,np.array([1 for _ in range(a.shape[-1])]))
