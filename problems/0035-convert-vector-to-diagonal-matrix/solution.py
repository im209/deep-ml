import numpy as np

def make_diagonal(x):
    # Your code here
    result=[]
    for i in range(len(x)):
        row=[]
        for j in range(len(x)):
            if i == j :
                row.append(x[i])
            else:
                row.append(0)
        result.append(row)
        

    return result