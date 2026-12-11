import numpy as np
def train_neuron(features: np.ndarray, labels: np.ndarray, initial_weights: np.ndarray, initial_bias: float, learning_rate: float, epochs: int) -> (np.ndarray, float, list[float]):
    # Your code here
    mse_value=[]

    weights = initial_weights
    bias = initial_bias
    for epoch in range(epochs):
        #1. forward
        z= features @ weights + bias
        y_prime = 1/(1+np.exp(-z))
        #2. mse
        mse=np.mean((y_prime-labels)**2)
        mse_value.append(np.round(mse,4))
        #3.backward

        dz=(2/len(labels)) * (y_prime-labels) * y_prime*(1-y_prime)
        dw=features.T@dz
        db=np.sum(dz)

        weights -= learning_rate * dw
        bias -= learning_rate * db
    
    return (
        np.round(weights, 4).tolist(),
        round(bias, 4),
        mse_value
    )