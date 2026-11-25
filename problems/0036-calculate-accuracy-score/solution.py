
import numpy as np

def accuracy_score(y_true, y_pred):
    cnt = 0

    for true, pred in zip(y_true, y_pred):
        if true == pred:
            cnt += 1

    return cnt / len(y_true)
