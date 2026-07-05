"""Part 3: Integrate f(x) = e^{x^2} over the interval [0, 1].

Three numerical methods are implemented: composite trapezoidal, composite
Simpson and Gauss-Legendre quadrature. Each result is compared against a
high-accuracy reference value together with its absolute error.
"""

import numpy as np

A, B = 0.0, 1.0


def f(x):
    return np.exp(x**2)


def trapezoidal(func, a, b, n):
    """Composite trapezoidal rule with n subintervals."""
    x = np.linspace(a, b, n + 1)
    y = func(x)
    h = (b - a) / n
    return h * (0.5 * y[0] + y[1:-1].sum() + 0.5 * y[-1])


def simpson(func, a, b, n):
    """Composite Simpson's rule with n subintervals (n is made even)."""
    if n % 2 == 1:
        n += 1
    x = np.linspace(a, b, n + 1)
    y = func(x)
    h = (b - a) / n
    return h / 3 * (y[0] + y[-1] + 4 * y[1:-1:2].sum() + 2 * y[2:-2:2].sum())


def gauss_legendre(func, a, b, n):
    """Gauss-Legendre quadrature with n nodes on the interval [a, b]."""
    nodes, weights = np.polynomial.legendre.leggauss(n)
    midpoint = 0.5 * (b + a)
    half_width = 0.5 * (b - a)
    return half_width * np.sum(weights * func(half_width * nodes + midpoint))


def main():
    # High-order Gauss quadrature gives a machine-precision reference value.
    reference = gauss_legendre(f, A, B, 64)
    print(f"Reference value (64-point Gauss): {reference:.15f}\n")

    n = 10
    methods = {
        "Trapezoidal": trapezoidal(f, A, B, n),
        "Simpson": simpson(f, A, B, n),
        "Gauss-Legendre (5-pt)": gauss_legendre(f, A, B, 5),
    }

    print(f"{'Method':<24}{'Result':<20}{'Absolute error':<20}")
    print("-" * 64)
    for name, value in methods.items():
        print(f"{name:<24}{value:<20.15f}{abs(value - reference):<20.3e}")


if __name__ == "__main__":
    main()
