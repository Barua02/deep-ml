def calculate_matrix_mean(matrix: list[list[float]], mode: str) -> list[float]:

    row = len(matrix)
    col = len(matrix[0])
    ans = []

    if mode == 'row':
        for i in range(row):
            row_sum = 0
            for j in range(col):
                row_sum += matrix[i][j]
            ans.append(row_sum/col)
    
    else:
        for i in range(col):
            col_sum = 0
            for j in range(row):
                col_sum += matrix[j][i]
            ans.append(col_sum/row)

    







    return ans