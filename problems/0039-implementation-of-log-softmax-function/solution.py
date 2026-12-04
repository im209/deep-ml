import numpy as np

def log_softmax(scores: np.ndarray) -> np.ndarray:
    # Your code here
    scores=np.array(scores)

    boon_mo = np.sum(np.exp(scores))

    softmax = np.exp(scores)/boon_mo

    log_softmax = np.log(softmax)
    
    return np.round(log_softmax, 4).tolist()