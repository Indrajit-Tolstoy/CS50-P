import numpy as np
import sympy as sp

# ----------------------------------------------------------------------
# Expression handling
# ----------------------------------------------------------------------
def safe_sympy_expr(expr_str: str):
    allowed_funcs = {
        "sin": sp.sin,
        "cos": sp.cos,
        "tan": sp.tan,
        "exp": sp.exp,
        "log": sp.log,
        "sqrt": sp.sqrt,
        "asin": sp.asin,
        "acos": sp.acos,
        "atan": sp.atan,
        "sinh": sp.sinh,
        "cosh": sp.cosh,
        "tanh": sp.tanh,
        "Abs": sp.Abs,
        "abs": sp.Abs,
        "pi": sp.pi,
        "e": sp.E,
    }

    x = sp.Symbol("x")
    expr = sp.sympify(expr_str, locals=allowed_funcs)

    if not expr.free_symbols:
        raise ValueError("Expression must contain variable 'x'")

    return expr


def sympy_to_lambda(expr):
    return sp.lambdify(sp.Symbol("x"), expr, modules=["numpy"])


# ----------------------------------------------------------------------
# Numerical algorithms
# ----------------------------------------------------------------------
def trapezoidal_rule(f, a, b, n):
    x = np.linspace(a, b, n + 1)
    y = f(x)
    h = (b - a) / n
    integral = (h / 2) * (y[0] + 2 * np.sum(y[1:-1]) + y[-1])
    return integral, x, y


def finite_difference_derivative(f, x0, h=1e-6):
    return (f(x0 + h) - f(x0 - h)) / (2 * h)


def newton_raphson(f, df, x0, tol=1e-6, max_iter=20):
    xn = x0
    for i in range(max_iter):
        fxn = f(xn)
        dfxn = df(xn)
        if dfxn == 0:
            raise ZeroDivisionError("Derivative became zero")
        xn1 = xn - fxn / dfxn
        yield i, xn, fxn, dfxn, xn1
        if abs(xn1 - xn) < tol:
            break
        xn = xn1
