import numpy as np

def outer(a: np.ndarray, b: np.ndarray) -> np.ndarray:
    """Outer product of 1-D arrays a and b via broadcasting."""
    # Your code here
    result = []
    for i in a:
        result.append((i * b).tolist())
    return np.array(result)
