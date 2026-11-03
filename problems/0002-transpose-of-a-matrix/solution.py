def transpose_matrix(a: list[list[int|float]]) -> list[list[int|float]]:
    """
    Transpose a 2D matrix by swapping rows and columns.
    
    Args:
        a: A 2D matrix of shape (m, n)
    
    Returns:
        The transposed matrix of shape (n, m)
    """
    # Your code here

    row = len(a)
    col = len(a[0])

    
    ans = [[0 for j in range(row)] for i in range(col)]

    for i in range(row):
        for j in range(col):
            ans[j][i] = a[i][j]
    
    return ans

    
    pass