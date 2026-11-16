def empirical_pmf(samples):
    """
    Given an iterable of integer samples, return a list of (value, probability)
    pairs sorted by value ascending.
    """
    # TODO: Implement the function

    if not samples:
        return []

    n = len(samples)
    ans = []
    
    val = samples[0]
    cnt = 0
    for i in range(n):
        if val == samples[i]:
            cnt += 1
        else:
            ans.append((val, cnt / n))
            val = samples[i]           
            cnt = 1
    ans.append((val, cnt / n))
    return ans
