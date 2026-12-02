import math

def softmax(scores: list[float]) -> list[float]:
    # Your code here
    score=[]
    m=max(scores)
    z=[math.exp(x-m) for x in scores]

    p=sum(z)

    for x in z:
        x=x/p

        score.append(x)

    return score