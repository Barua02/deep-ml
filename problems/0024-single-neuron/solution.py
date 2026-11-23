import math

def single_neuron_model(features: list[list[float]], labels: list[int], weights: list[float], bias: float) -> (list[float], float):
    # Your code here
    fea_row = len(features)
    fea_col = len(features[0])
    probabilities = []
    mse = 0

    for i in range(fea_row):
        z = 0
        for j in range(fea_col):
            z += (features[i][j]*weights[j])
        z += bias
        sigmoid_z = 1/(1+math.exp(-z))
        probabilities.append(round(sigmoid_z,4))
        mse += (sigmoid_z - labels[i])**2
            
    return probabilities, round(mse/len(labels),4)