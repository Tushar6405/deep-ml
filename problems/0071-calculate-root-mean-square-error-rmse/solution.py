
import numpy as np

def rmse(y_true, y_pred):
    # Write your code here
    y_true, y_pred = np.array(y_true, dtype=float), np.array(y_pred, dtype=float)
    if y_true.shape != y_pred.shape or y_true.size == 0:
        raise ValueError("Arrays must be non-empty and have the same shape")
    return round(float(np.sqrt(np.mean((y_true - y_pred) ** 2))), 3)
