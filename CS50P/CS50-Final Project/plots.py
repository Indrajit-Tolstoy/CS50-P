import numpy as np
import matplotlib.pyplot as plt

from numerical_methods import (
    safe_sympy_expr,
    sympy_to_lambda
)


def plot_trapezoids(ax, xs, ys, n):
    ax.clear()
    ax.plot(xs, ys, "b-", label="f(x)")

    for i in range(n):
        ax.fill_between(
            [xs[i], xs[i + 1]],
            [ys[i], ys[i + 1]],
            color="orange",
            alpha=0.3,
        )
        ax.plot([xs[i], xs[i]], [0, ys[i]], "k:", lw=0.5)
        ax.plot([xs[i + 1], xs[i + 1]], [0, ys[i + 1]], "k:", lw=0.5)

    ax.set_title("Trapezoidal Rule")
    ax.set_xlabel("x")
    ax.set_ylabel("y")
    ax.grid(True, ls="--", lw=0.5)
    ax.legend()


def plot_derivative(ax, f, x0, slope):
    ax.clear()
    xs = np.linspace(x0 - 2, x0 + 2, 400)
    ys = f(xs)

    ax.plot(xs, ys, "b-", label="f(x)")
    y0 = f(x0)
    ax.plot(x0, y0, "ro")
    ax.plot(xs, slope * (xs - x0) + y0, "g--", label="Tangent")

    ax.set_title("Numerical Differentiation")
    ax.set_xlabel("x")
    ax.set_ylabel("y")
    ax.legend()
    ax.grid(True, ls="--", lw=0.5)


def plot_newton_iteration(ax, expr_str, xs_hist, fxs_hist, xn, fxn, dfxn, xn1):
    ax.clear()

    expr = safe_sympy_expr(expr_str)
    f = sympy_to_lambda(expr)

    all_x = np.array(xs_hist + [xn1])
    x_min, x_max = all_x.min() - 1, all_x.max() + 1
    xs_plot = np.linspace(x_min, x_max, 400)

    ax.plot(xs_plot, f(xs_plot), "b-", label="f(x)")
    ax.plot(xs_hist, fxs_hist, "bo", label="Previous guesses")
    ax.plot(xn, fxn, "ro", label="Current guess")

    ax.plot(xs_plot, dfxn * (xs_plot - xn) + fxn, "g--", label="Tangent")
    ax.plot(xn1, 0, "mx", markersize=10, label="Next estimate")

    ax.axhline(0, color="k", lw=0.5)
    ax.set_title("Newton–Raphson Iteration")
    ax.legend()
    ax.grid(True, ls="--", lw=0.5)
