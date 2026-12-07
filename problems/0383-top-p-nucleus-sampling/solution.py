
import numpy as np

def top_p_sampling(logits: list[float], p: float) -> list[float]:

    logits = np.array(logits)

    # 1. Softmax
    probs = np.exp(logits - np.max(logits))
    probs = probs / np.sum(probs)

    # 2. Sort by descending probability
    idx = np.argsort(-probs, kind="stable")
    sorted_probs = probs[idx]

    # 3. Cumulative sum
    cumsum = np.cumsum(sorted_probs)

    # 4. Find nucleus
    cutoff = np.searchsorted(cumsum, p, side="left")
    keep_idx = idx[:cutoff + 1]

    # 5. Filter and renormalize
    result = np.zeros(len(probs))
    result[keep_idx] = probs[keep_idx]
    result = result / np.sum(result)

    return [round(x, 4) for x in result]
