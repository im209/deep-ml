import numpy as np

def perplexity(chances):
    # chances: the chance the model gave each actual next word
    # return how confused it was, as "like choosing among k words"
    b=0

    for i in chances:
        a=np.log(i)
        b+=a
    b=-1/len(chances)*b

    c=np.exp(b)
    return c
