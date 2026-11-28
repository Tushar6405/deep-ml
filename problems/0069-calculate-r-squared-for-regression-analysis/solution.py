
import numpy as np

def r_squared(y_true, y_pred):
    # Write your code here
    y_true, y_pred = np.array(y_true, dtype=float), np.array(y_pred, dtype=float)
    ss_res = np.sum((y_true - y_pred) ** 2)
    ss_tot = np.sum((y_true - np.mean(y_true)) ** 2)
    if ss_tot == 0:
        return 0.0
    return round(float(1 - ss_res / ss_tot), 3)
