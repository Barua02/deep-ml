import numpy as np

def train_neuron(features, labels, initial_weights, initial_bias, learning_rate, epochs):
    X = np.asarray(features, dtype=float)
    y = np.asarray(labels, dtype=float)
    w = np.asarray(initial_weights, dtype=float).copy()
    b = float(initial_bias)
    m = len(y)
    mse_values = []

    for _ in range(epochs):
        a = 1 / (1 + np.exp(-(X @ w + b)))                      # forward pass
        err = a - y
        mse_values.append(round(float(np.mean(err ** 2)), 4))   # recorded before the update

        dz = 2 * err * a * (1 - a) / m                          # dL/dz for each example
        w = w - learning_rate * (X.T @ dz)                      # dL/dw
        b = b - learning_rate * dz.sum()                        # dL/db

    return np.round(w, 4), round(float(b), 4), mse_values