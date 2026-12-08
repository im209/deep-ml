import numpy as np

def calculate_correlation_matrix(X, Y=None):
    # Your code here
    if Y is None:
        Y=X

    x=X-np.mean(X, axis=0)
    y=Y-np.mean(Y, axis=0)

    cov=(x.T@y)/len(x)


    x_std=np.std(x, axis=0) # 열별 분산
    y_std=np.std(y, axis=0)

    corr=cov/np.outer(x_std,y_std)


    return corr