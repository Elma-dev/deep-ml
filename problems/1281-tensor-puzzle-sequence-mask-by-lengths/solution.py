import numpy as np

def sequence_mask(values: np.ndarray, lengths: np.ndarray) -> np.ndarray:
    """Zero out positions j >= lengths[i] in each row i."""
    for i,v in enumerate(lengths):
        values[i,v:] = 0
    return values
