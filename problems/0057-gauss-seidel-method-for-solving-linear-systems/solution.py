import numpy as np

def gauss_seidel(A, b, n, x_ini=None):
    A, b = np.array(A, dtype=float), np.array(b, dtype=float)
    x = np.zeros(len(b)) if x_ini is None else np.array(x_ini, dtype=float)
    for _ in range(n):
        for i in range(len(b)):
            s = np.dot(A[i, :i], x[:i]) + np.dot(A[i, i + 1:], x[i + 1:])
            x[i] = (b[i] - s) / A[i, i]
    return np.round(x, 4).tolist()
