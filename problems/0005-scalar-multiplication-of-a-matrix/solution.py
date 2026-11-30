def scalar_multiply(matrix: list[list[int|float]], scalar: int|float) -> list[list[int|float]]:
    # Your code here
    arr=[]
    for i in range(len(matrix)):
        temp=[]
        for j in range(len(matrix)):
            multiplier=scalar*matrix[i][j]
            temp.append(multiplier)
        arr.append(temp)
    return arr