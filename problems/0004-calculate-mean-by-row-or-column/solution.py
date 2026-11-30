def calculate_matrix_mean(matrix: list[list[float]], mode: str) -> list[float]:
    arr=[]
    if mode=='row':
        
        for row in range(len(matrix)):
            
            means=sum(matrix[row])/len(matrix[row])
            arr.append(means)

    else:
        for col in range(len(matrix[0])):
            total=0
            for row in range(len(matrix)):
                total+=matrix[row][col]
                
            means=total/len(matrix)
            arr.append(means)
    return arr