
import numpy as np

def gini_impurity(y):
    """
    Calculate Gini Impurity for a list of class labels.

    :param y: List of class labels
    :return: Gini Impurity rounded to three decimal places
    """
    y = np.array(y)
    _, counts = np.unique(y, return_counts=True)
    p = counts / counts.sum()
    return round(float(1 - np.sum(p**2)), 3)