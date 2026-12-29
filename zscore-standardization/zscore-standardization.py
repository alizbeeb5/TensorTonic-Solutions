import numpy as np

def zscore_standardize(X: list, axis: int = 0, eps: float = 1e-12) -> np.ndarray:
    """
    Returns population Z-scores as a NumPy array matching the shape of X.
    """
    # Write code here
    x = np.asarray(X)
    mean = np.mean(x,axis = axis, keepdims =True)
    std = np.std(x,axis = axis, keepdims = True)
    den = np.where(std<=eps, 1,std)
    z = (x-mean)/den
    return np.where(std<=eps, 0, z)
    pass