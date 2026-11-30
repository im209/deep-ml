def calculate_eigenvalues(matrix: list[list[float|int]]) -> list[float]:
    eigenvalues=[]
    trace=matrix[0][0]+matrix[1][1]
    det=(matrix[0][0]*matrix[1][1]) - (matrix[0][1]*matrix[1][0])

    D = trace ** 2 - 4 * det

    eigenvalue1= (trace+ (D**0.5)) /2
    eigenvalue2 = (trace-(D**0.5)) /2 

    eigenvalues.append(eigenvalue1)
    eigenvalues.append(eigenvalue2)
    
    return eigenvalues