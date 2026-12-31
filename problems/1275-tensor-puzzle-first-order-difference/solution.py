import numpy as np

def diff(a: np.ndarray) -> np.ndarray:
    """out[0]=a[0]; out[i]=a[i]-a[i-1] for i>0."""
    [1,2,3]
    [0,1,2]
    # Your code here
    b = a[:-1].copy()
    b = np.insert(b,0,0)
    return a - b