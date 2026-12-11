import numpy as np

def matrix_transpose(A: list) -> np.ndarray:
    """
    Returns the transposed matrix as a NumPy array.
    """
    n = len(A)
    m = len(A[0])
    B = np.zeros((m, n))
    for i in range(n):
            B[:, i] = A[i]
    return B
