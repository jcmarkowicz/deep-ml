import numpy as np

def ones(n: int) -> np.ndarray:
    """Return a length-n float vector of ones without calling np.ones."""
    # Your code here

    return list(np.arange(1,n+1) / np.arange(1, n+1))
