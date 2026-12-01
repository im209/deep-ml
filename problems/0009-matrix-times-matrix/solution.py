def matrixmul(a, b):
    if len(a[0]) != len(b):
        return -1
    c = []
    for i in range(len(a)):
        temp = []
        for j in range(len(b[0])):
            value=0
            for k in range(len(b)):
                value+=a[i][k]*b[k][j]
            temp.append(value)

            # temp에 결과 추가

        c.append(temp)

    return c