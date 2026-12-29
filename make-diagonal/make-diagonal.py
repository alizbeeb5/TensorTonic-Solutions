import numpy as np

def make_diagonal(v: list) -> np.ndarray:
    """
    Returns a NumPy array with shape (N, N).
    """
    # Write code here
    v = np.asarray(v)
    n = len(v)
    D = np.zeros((n,n),dtype=v.dtype)
    i = np.arange(n)
    D[i,i] = v
    return D
    pass