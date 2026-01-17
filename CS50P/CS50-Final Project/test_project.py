import math
import pytest
import sympy as sp

from numerical_methods import (
    safe_sympy_expr,
    sympy_to_lambda,
    trapezoidal_rule,
    finite_difference_derivative,
    newton_raphson,
)

# ---------------- safe_sympy_expr ----------------

def test_safe_sympy_expr_valid():
    expr = safe_sympy_expr("sin(x)")
    assert isinstance(expr, sp.Expr)

# ---------------- sympy_to_lambda ----------------

def test_sympy_to_lambda():
    expr = safe_sympy_expr("x**2")
    f = sympy_to_lambda(expr)
    assert f(3) == 9

# ---------------- trapezoidal_rule ----------------

def test_trapezoidal_simple_function():
    f = lambda x: x
    val, xs, ys = trapezoidal_rule(f, 0, 1, 100)
    assert abs(val - 0.5) < 1e-3

def test_trapezoidal_constant():
    f = lambda x: 5
    val, xs, ys = trapezoidal_rule(f, 0, 2, 10)
    assert abs(val - 10) < 1e-6

def test_trapezoidal_invalid_n():
    with pytest.raises(Exception):
        trapezoidal_rule(lambda x: x, 0, 1, 0)


# ---------------- finite_difference_derivative ----------------

def test_derivative_polynomial():
    f = lambda x: x**2
    val = finite_difference_derivative(f, 2.0, 1e-5)
    assert abs(val - 4.0) < 1e-3

def test_derivative_sin():
    f = math.sin
    val = finite_difference_derivative(f, 0.0, 1e-5)
    assert abs(val - 1.0) < 1e-3


# ---------------- newton_raphson ----------------

def test_newton_raphson_converges():
    f = lambda x: x**2 - 2
    df = lambda x: 2 * x

    result = None
    for _, xn, fxn, dfxn, xn1 in newton_raphson(f, df, 1.0):
        result = xn1

    assert abs(result - math.sqrt(2)) < 1e-6

def test_newton_raphson_zero_derivative():
    f = lambda x: x**3
    df = lambda x: 3 * x**2

    with pytest.raises(Exception):
        list(newton_raphson(f, df, 0.0))
