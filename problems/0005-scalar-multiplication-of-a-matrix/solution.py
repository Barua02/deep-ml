def scalar_multiply(matrix: list[list[int|float]], scalar: int|float) -> list[list[int|float]]:
    # Your code here

    row = len(matrix)
    col = len(matrix[0])
    
    for i in range(row):
        for j in range(col):
            tmp = matrix[i][j]
            matrix[i][j] = tmp * scalar 
    
    return matrix
