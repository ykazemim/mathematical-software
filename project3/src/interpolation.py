"""Part 1: Lagrange and natural cubic spline interpolation.

Computes the exact (symbolic) Lagrange polynomial and natural cubic spline for
the given data points, prints their analytical expressions, and saves a plot of
both interpolants together with the original points.
"""

from pathlib import Path

import matplotlib.pyplot as plt
import numpy as np
import sympy as sp

POINTS = [(1, 1), (2, 3), (3, 5), (4, 8), (5, 5), (6, 2)]

FIGURES_DIR = Path(__file__).resolve().parent.parent / "figures"

x = sp.symbols("x")


def lagrange_polynomial(points):
    """Return the Lagrange interpolating polynomial in expanded symbolic form."""
    xs = [sp.Integer(px) for px, _ in points]
    ys = [sp.Integer(py) for _, py in points]
    n = len(points)

    polynomial = sp.Integer(0)
    for i in range(n):
        term = ys[i]
        for j in range(n):
            if j != i:
                term *= (x - xs[j]) / (xs[i] - xs[j])
        polynomial += term

    return sp.expand(polynomial)


def natural_cubic_spline(points):
    """Return the natural cubic spline as a list of (expression, interval)."""
    xs = [sp.Integer(px) for px, _ in points]
    ys = [sp.Rational(py) for _, py in points]
    n = len(points) - 1
    h = [xs[i + 1] - xs[i] for i in range(n)]

    # Second derivatives at the nodes; the natural condition gives M0 = Mn = 0.
    moments = sp.symbols(f"M0:{n + 1}")
    equations = [sp.Eq(moments[0], 0), sp.Eq(moments[n], 0)]
    for i in range(1, n):
        equations.append(
            sp.Eq(
                h[i - 1] * moments[i - 1]
                + 2 * (h[i - 1] + h[i]) * moments[i]
                + h[i] * moments[i + 1],
                6 * ((ys[i + 1] - ys[i]) / h[i] - (ys[i] - ys[i - 1]) / h[i - 1]),
            )
        )
    solution = sp.solve(equations, moments, dict=True)[0]
    m = [solution[moments[i]] for i in range(n + 1)]

    pieces = []
    for i in range(n):
        xi, xi1, hi = xs[i], xs[i + 1], h[i]
        segment = (
            m[i] * (xi1 - x) ** 3 / (6 * hi)
            + m[i + 1] * (x - xi) ** 3 / (6 * hi)
            + (ys[i] - m[i] * hi**2 / 6) * (xi1 - x) / hi
            + (ys[i + 1] - m[i + 1] * hi**2 / 6) * (x - xi) / hi
        )
        pieces.append((sp.expand(segment), (xi, xi1)))

    return pieces


def evaluate_spline(pieces, xv):
    """Evaluate the piecewise spline on an array of points."""
    yv = np.empty_like(xv)
    for segment, (xi, xi1) in pieces:
        seg_func = sp.lambdify(x, segment, "numpy")
        mask = (xv >= float(xi)) & (xv <= float(xi1))
        yv[mask] = seg_func(xv[mask])
    return yv


def plot_interpolations(lagrange, pieces):
    """Plot the Lagrange polynomial and spline alongside the data and save it."""
    px = np.array([p[0] for p in POINTS], dtype=float)
    py = np.array([p[1] for p in POINTS], dtype=float)
    xv = np.linspace(px.min(), px.max(), 400)

    lagrange_func = sp.lambdify(x, lagrange, "numpy")

    plt.figure(figsize=(8, 5))
    plt.plot(xv, lagrange_func(xv), label="Lagrange polynomial", color="tab:blue")
    plt.plot(xv, evaluate_spline(pieces, xv), label="Natural cubic spline",
             color="tab:green", linestyle="--")
    plt.scatter(px, py, color="tab:red", zorder=5, label="Data points")
    plt.xlabel("x")
    plt.ylabel("y")
    plt.title("Lagrange vs. Natural Cubic Spline Interpolation")
    plt.legend()
    plt.grid(True, alpha=0.3)
    plt.tight_layout()

    FIGURES_DIR.mkdir(exist_ok=True)
    output = FIGURES_DIR / "interpolation.png"
    plt.savefig(output, dpi=150)
    plt.close()
    return output


def main():
    lagrange = lagrange_polynomial(POINTS)
    pieces = natural_cubic_spline(POINTS)

    print("Lagrange interpolating polynomial:")
    print(f"  P(x) = {lagrange}\n")

    print("Natural cubic spline (piecewise):")
    for segment, (xi, xi1) in pieces:
        print(f"  on [{xi}, {xi1}]: S(x) = {segment}")

    output = plot_interpolations(lagrange, pieces)
    print(f"\nFigure saved to: {output}")


if __name__ == "__main__":
    main()
