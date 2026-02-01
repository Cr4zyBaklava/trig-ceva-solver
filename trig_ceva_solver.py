import sympy as sp
import numpy as np
import math

"""
Ceva's Theorem Trigonometric Solver
Author: [Your Name/GitHub Username]
Description: Solves equations in the form of sin(ax+b)/sin(cx+d) = A
where A is a ratio of sine products, typically found in geometric problems.
"""


def to_rad(angle_deg):
    """Converts degrees to radians for SymPy symbolic processing."""
    return angle_deg * sp.pi / 180


def solve_ceva_equation():
    x = sp.symbols('x', real=True)

    print("\n--- Trigonometric Equation Solver ---")
    print("Form: sin(ax + b) / sin(cx + d) = [sin(e) * sin(f)] / [sin(g) * sin(h)]")

    try:
        # Equation coefficients
        a = float(input("Enter a: "))
        b = float(input("Enter b: "))
        c = float(input("Enter c: "))
        d = float(input("Enter d: "))

        # Target ratio angles
        e = float(input("Enter e: "))
        f = float(input("Enter f: "))
        g = float(input("Enter g: "))
        h = float(input("Enter h: "))
    except ValueError:
        print("Error: Please enter valid numerical values.")
        return

    # Calculate target ratio (A)
    target_ratio = (sp.sin(to_rad(e)) * sp.sin(to_rad(f))) / \
                   (sp.sin(to_rad(g)) * sp.sin(to_rad(h)))

    # Transformation to f(x) = sin(ax+b) - A * sin(cx+d) = 0
    # This avoids division by zero errors during numerical solving
    lhs_num = sp.sin(to_rad(a * x + b))
    lhs_den = sp.sin(to_rad(c * x + d))
    equation = lhs_num - target_ratio * lhs_den

    # Numerical scan between 0 and 180 degrees
    f_numeric = sp.lambdify(x, equation, 'numpy')
    search_range = np.linspace(0, 180, 2000)
    y_values = f_numeric(search_range)

    found_roots = []
    for i in range(len(y_values) - 1):
        # Detect sign change (root exists in interval)
        if y_values[i] * y_values[i + 1] <= 0:
            guess = (search_range[i] + search_range[i + 1]) / 2
            try:
                sol = sp.nsolve(equation, x, guess, tol=1e-12)
                sol_val = float(sol)

                # Constrain to 0-180 degrees
                if 0 <= sol_val <= 180:
                    found_roots.append(round(sol_val, 6))
            except:
                continue

    # Remove duplicates and validate (ensure denominator != 0)
    unique_roots = sorted(list(set(found_roots)))
    final_solutions = []

    for sol in unique_roots:
        denom_val = float(lhs_den.subs(x, sol))
        if abs(denom_val) > 1e-9:
            final_solutions.append(sol)

    # Final Output
    print("\n" + "=" * 40)
    print(f"Solutions in Range [0°, 180°]:")
    if final_solutions:
        for i, val in enumerate(final_solutions, 1):
            print(f"  x{i} = {val}°")
    else:
        print("  No solutions found in this range.")
    print("=" * 40)


if __name__ == "__main__":
    solve_ceva_equation()