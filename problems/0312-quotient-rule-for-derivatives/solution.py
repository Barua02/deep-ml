import numpy as np

def quotient_rule_derivative(g_coeffs: list, h_coeffs: list, x: float) -> float:
    """
    Compute the derivative of f(x) = g(x)/h(x) at point x using the quotient rule.
    
    Args:
        g_coeffs: Coefficients of numerator polynomial in descending order
        h_coeffs: Coefficients of denominator polynomial in descending order
        x: Point at which to evaluate the derivative
        
    Returns:
        The derivative value f'(x)
    """
    # Your code here

    n = len(g_coeffs)
    m = len(h_coeffs)

    g_x = 0
    h_x = 0

    for i in range(n-1,-1,-1):
        g_x += g_coeffs[n-i-1]*(x**i)
    
    for i in range(m-1,-1,-1):
        h_x += h_coeffs[m-i-1]*(x**i)
    
    g_prime_x = 0
    h_prime_x = 0

    for i in range(n-1,0,-1):
        g_prime_x += g_coeffs[n-i-1]*i*(x**(i-1))

    for i in range(m-1,0,-1):
        h_prime_x += h_coeffs[m-i-1]*i*(x**(i-1))
    
    ans = ((g_prime_x*h_x)-(g_x*h_prime_x))/(h_x)**2

    return ans










