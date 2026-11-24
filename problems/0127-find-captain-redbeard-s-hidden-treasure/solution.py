def deri_funcx(x: float) -> float:
    return 4*x**3 - 9*x**2

def find_treasure(start_x: float) -> float:
    eta = 0.01
    beta = 0.9
    x = start_x if start_x != 0 else 1e-3   # slope is exactly 0 at x=0, so nudge off it
    v = 0.0
    for _ in range(5000):
        v = beta * v - eta * deri_funcx(x)
        x = x + v
    return round(x, 2)