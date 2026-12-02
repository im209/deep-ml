import math

def sentence_score(chances):
    # chances: the chance of each word in the sentence, in order
    # return one score: a likelier sentence scores higher

    b=0
    for i in chances:
        
        a=math.log(i)

        b+=a
    
    return b

