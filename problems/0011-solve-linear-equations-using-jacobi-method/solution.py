import numpy as np
def solve_jacobi(A: np.ndarray, b: np.ndarray, n: int) -> list:
    '''
    a=matrix, x랑 b는 vector
    '''
    x=np.zeros(len(b))
    
    A=np.array(A)
    b=np.array(b)

    D=np.diag(A) 
    R= A-np.diag(D)

    for _ in range(n):
        x=  (b-R@x)/D
        
    return np.round(x,4).tolist()
            

    