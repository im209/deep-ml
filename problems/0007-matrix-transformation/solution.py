import numpy as np

def transform_matrix(A: list[list[int|float]], T: list[list[int|float]], S: list[list[int|float]]) -> list[list[int|float]]:

    if np.linalg.det(A)==0 or np.linalg.det(T)==0 or np.linalg.det(S) == 0:
        return -1


    

    inverse_t = np.array((np.linalg.inv(T)))

    ta = np.matmul(inverse_t,A)
    
    transform_matrix=np.matmul(ta,S)
    
    return transform_matrix