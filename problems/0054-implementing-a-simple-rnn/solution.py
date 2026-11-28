import numpy as np

def rnn_forward(input_sequence: list[list[float]], initial_hidden_state: list[float], Wx: list[list[float]], Wh: list[list[float]], b: list[float]) -> list[float]:
    # Your code here
    h = np.array(initial_hidden_state, dtype=float)
    Wx, Wh, b = np.array(Wx), np.array(Wh), np.array(b)
    for x in input_sequence:
        h = np.tanh(Wx @ np.array(x) + Wh @ h + b)
    return np.round(h, 4).tolist()