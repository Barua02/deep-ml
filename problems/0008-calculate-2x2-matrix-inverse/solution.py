def inverse_2x2(matrix: list[list[float]]) -> list[list[float]] | None:
    """
    Calculate the inverse of a 2x2 matrix.
    
    Args:
        matrix: A 2x2 matrix represented as [[a, b], [c, d]]
    
    Returns:
        The inverse matrix as a 2x2 list, or None if the matrix is singular
        (i.e., determinant equals zero)
    """
    # Your code here
    n=m=2
    
    matrix = [row[:] for row in matrix]

    det_mtrix = (matrix[0][0]*matrix[1][1])-(matrix[0][1]*matrix[1][0])

    if det_mtrix==0:
        return None
        

    for i in range(n-1):
        for j in range(m):
            tmp = 0
            tmp = matrix[i][j]
            if i==0 and j==0:
                matrix[i][j]=(matrix[i+1][j+1])/det_mtrix
                matrix[i+1][j+1] = (tmp)/det_mtrix
            else:
                matrix[i][j]=(-1*matrix[i][j])/det_mtrix
                matrix[j][i]=(-1*matrix[j][i])/det_mtrix
    return matrix
    pass