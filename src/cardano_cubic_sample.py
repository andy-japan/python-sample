"""
Cardano's formula sample for solving cubic equations of the form:
    ax^3 + bx^2 + cx + d = 0

This script provides a function to solve cubic equations using Cardano's method.
"""
import cmath

def solve_cubic(a, b, c, d):
    """
    Solves cubic equation ax^3 + bx^2 + cx + d = 0 using Cardano's formula.
    Returns a list of three roots (may be complex).
    """
    if a == 0:
        raise ValueError("Coefficient 'a' must not be zero.")
    # Depressed cubic: x^3 + px + q = 0
    p = (3*a*c - b**2) / (3*a**2)
    q = (2*b**3 - 9*a*b*c + 27*a**2*d) / (27*a**3)
    # Cardano's formula
    delta = (q/2)**2 + (p/3)**3
    sqrt_delta = cmath.sqrt(delta)
    u_cubed = -q/2 + sqrt_delta
    v_cubed = -q/2 - sqrt_delta
    u = u_cubed ** (1/3)
    v = v_cubed ** (1/3)
    # Three roots
    roots = []
    for k in range(3):
        omega = cmath.exp(2j * cmath.pi * k / 3)
        root = u * omega + v * omega.conjugate() - b / (3*a)
        roots.append(root)
    return roots

if __name__ == "__main__":
    # Example: x^3 - 6x^2 + 11x - 6 = 0 (roots: 1, 2, 3)
    a, b, c, d = 1, -6, 11, -6
    roots = solve_cubic(a, b, c, d)
    print("Roots:")
    for r in roots:
        print(r)
