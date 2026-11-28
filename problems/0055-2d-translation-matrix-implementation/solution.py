import numpy as np
def translate_object(points, tx, ty):
    pts = np.array(points, dtype=float)
    T = np.array([[1, 0, tx],
                  [0, 1, ty],
                  [0, 0, 1]])
    homog = np.hstack([pts, np.ones((len(pts), 1))])
    return (homog @ T.T)[:, :2].tolist()
                
