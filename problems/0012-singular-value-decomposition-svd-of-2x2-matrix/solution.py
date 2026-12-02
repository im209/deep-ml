import numpy as np

def svd_2x2_singular_values(A: np.ndarray) -> tuple:
    """
    Compute SVD of a 2x2 matrix using one Jacobi rotation.
    
    Args:
        A: A 2x2 numpy array
    
    Returns:
        Tuple (U, S, Vt) where A ≈ U @ diag(S) @ Vt
        - U: 2x2 orthogonal matrix
        - S: length-2 array of singular values
        - Vt: 2x2 orthogonal matrix (transpose of V)
    """
    B=A.T@A #AtA 구하기;
    theta=0.5*np.arctan2(2*B[0,1], B[0,0]-B[1,1]) #세타 구하기 
    
    c=np.cos(theta) #코사인
    s=np.sin(theta) # 사인 

    V=np.array([[c,-s],[s,c]]) #회전행렬

    S=np.sqrt(np.diag(V.T@B@V)) # singular vector

    U=(A@V)/S

    # Your code here
    return U, S, V.T