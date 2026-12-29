import numpy as np

def cosine_similarity(a: list, b: list) -> float:
    """
    Returns the cosine similarity as a Python float.
    """
    # Write code here
    norm = np.linalg.norm(a) * np.linalg.norm(b)
    if norm == 0 :
        return 0.0 
    return float(np.dot(a,b)/norm)
    pass