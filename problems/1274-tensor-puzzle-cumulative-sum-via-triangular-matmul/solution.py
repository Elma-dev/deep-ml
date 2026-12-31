import numpy as np

def cumsum(a: np.ndarray) -> np.ndarray:
    """Inclusive cumulative sum of 1-D array a without np.cumsum."""
    # Your code here
    result = []
    for i in range(a.shape[0]):
        result.append(a[:i+1].sum().item())
    return np.array(result)

