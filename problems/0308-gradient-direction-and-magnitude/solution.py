import numpy as np

def gradient_direction_magnitude(gradient: list) -> dict:
    """
    Calculate the magnitude and direction of a gradient vector.
    
    Args:
        gradient: A list representing the gradient vector
    
    Returns:
        Dictionary containing:
        - magnitude: The L2 norm of the gradient
        - direction: Unit vector in direction of steepest ascent
        - descent_direction: Unit vector in direction of steepest descent
    """
    # Your code here
    n = len(gradient)

    mag = np.linalg.norm(gradient, ord=2)
    dire = np.zeros(n)
    des_dir = np.zeros(n)

    if mag==0:
        for i in range(n):
            dire[i] = 0.0
            des_dir[i] = 0.0
    else:
        for i in range(n):
            dire[i] = gradient[i]/mag
            des_dir[i] = -1*dire[i]

    return {'magnitude': mag, 'direction':dire, 'descent_direction':des_dir}