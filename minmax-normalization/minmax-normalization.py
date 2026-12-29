import numpy as np

def minmax_scale(X: list, axis: int = 0, eps: float = 1e-12) -> np.ndarray:
    """
    Returns a floating-point NumPy array matching the shape of X.
    """
    # Write code here
    x = np.asarray(X)
    min = np.min(x,axis=axis, keepdims =True)
    max = np.max(x,axis = axis, keepdims = True)
    return(x-min)/(max-min+eps)
    pass