import numpy as np


def digit_network_forward(image, weights, biases):

    current = np.array(image).flatten()

    for weight, bias in zip(weights,biases):
        current = 1 / (1 + np.exp(-(weight @ current + bias)))
    
    predicted_digit = np.argmax(current)

    result = np.round(current, 4).tolist()

    return (result, predicted_digit)

    
