def relu(z: float) -> float:
    # Your code here

    result = max(0.0,z)
    if result > 0:
        return 1.0
    else:
        return 0.0
