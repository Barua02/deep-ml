import numpy as np

def batch_iterator(X, y=None, batch_size=2):

    result = []

    for i in range(0, len(X), batch_size):

        x_batch = X[i:i+batch_size]

        if y is not None:
            y_batch = y[i:i+batch_size]
            result.append([x_batch.tolist(), y_batch.tolist()])
        else:
            result.append(x_batch.tolist())

    return result