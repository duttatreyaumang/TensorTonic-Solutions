import numpy as np

def matrix_transpose(A: list) -> np.ndarray:
    """
    Returns the transposed matrix as a NumPy array.
    """
    n, m = len(A), len(A[0])
    r, c = np.arange(n), np.arange(m)
    r = r.reshape(n, 1)
    
    A = np.asarray(A)
    B = np.zeros((m, n))

    B[c, r] = A[r, c]
    return B
