def vector_sum(a: list[int|float], b: list[int|float]) -> list[int|float]:
    # Return the element-wise sum of vectors 'a' and 'b'.
    # If vectors have different lengths, return -1.

    n = len(a)
    m = len(b)

    if m != n:
        return -1
    
    vector = [0 for _ in range(n)]

    for i in range(n):
        vector[i]= a[i]+b[i]
    
    return vector

    pass