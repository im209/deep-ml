# def inverse_2x2(matrix: list[list[float]]) -> list[list[float]] | None:
#     """
#     Calculate the inverse of a 2x2 matrix.
    
#     Args:
#         matrix: A 2x2 matrix represented as [[a, b], [c, d]]
    
#     Returns:
#         The inverse matrix as a 2x2 list, or None if the matrix is singular
#         (i.e., determinant equals zero)
    
#     """
#     matrix = []
#     if matrix[0][0]*matrix[1][1] -matrix[1][0]*matrix[0][1] == 0:
#         return None
#     det = matrix[0][0]*matrix[1][1] -matrix[1][0]*matrix[0][1]
#     matrix[0][0], matrix[1][1]=matrix[1][1],matrix[0][0]

#     matrix[1][0], matrix[0][1]=-matrix[1][0], -matrix[0][1]

    
#     for i in range(len(matrix)):
#         for j in range(len(matrix)):

#             matrix[i][j]= 1/det *matrix[i][j]
#     return matrix

def inverse_2x2(matrix: list[list[float]]) -> list[list[float]] | None:

    a, b = matrix[0]
    c, d = matrix[1]

    det = a*d - b*c

    if det == 0:
        return None

    return [[d/det, -b/det],
            [-c/det, a/det]]
    