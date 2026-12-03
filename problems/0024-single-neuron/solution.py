import math
def single_neuron_model(features: list[list[float]], labels: list[int], weights: list[float], bias: float) -> (list[float], float):
    # Your code here
    param = []

    for i in range(len(features)):
        z=0
        for j in range(len(weights)):
            z+= features[i][j] *weights[j]
        param.append(z+bias)
    
    
    probabilities =[]

    for z in param:
        p = 1/(1+math.exp(-z))

        probabilities.append(p)


    mse = 0

    for i in range(len(labels)):
        mse += (probabilities[i]-labels[i])**2

    mse= mse/len(labels)


    return probabilities, mse