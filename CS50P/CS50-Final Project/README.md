# NUMERICAL METHODS VISUALIZER
Name : Indrajit Das

Github & edx user name : Indrajit-Tolstoy, dasindrajit909_id

Location : Salar, India

Date : January 12, 2026

Video demo :

## Project structure
|-- project.py

|--numerical_methods.py

|--plots.py

|--test_project.py

|--README.md

## Description
Numerical Methods Visualizer is a python-based application that helps users to understand and visualize various numerical mehtods(Integration, Differentiation & Newton-Raphson Method) used in mathematics and computational physics. It provides both calculations and graphical representations using an interactive interface. I divide my project in four files : project.py (Main application), numerical_methods.py (Numerical algorithms), plots.py (Graph plotting utilities) and test_project.py (pytest test cases)

### Features
- **Trapezoidal Rule for numerical integration**

    The trapezoidal rule is a numerical method used to approzimate the definite integral of function

    $\int_a^b f(x)\,dx$

    The idea is to divide the interval [a,b] into n small subintervals and approximate the area under the curve using trapezoids . If the interval is divided into n equal parts, then h = (b-a)/n

    The approximate integral is given by :

    $\int_a^b f(x)\,dx \approx \frac{h}{2}[f(x_0) + 2f(x_1) + \cdots + f(x_n)]$

- **Differentiation using Central Difference Formula**

    Numerical differentiation is used to approximate the derivative of a function at a specific point.

    The derivative of a function at a point $x_0$ is defined as:

    $f'(x_0) = \lim_{h \to 0} \frac{f(x_0 + h) - f(x_0)}{h}$

    Since taking a limit is not possible numerically, I approximate it using a Central Difference Formula

    $f'(x_0) \approx \frac{f(x_0 + h) - f(x_0 - h)}{2h}$


- **Root finding using Newton-Raphson method**

    The Newton-Raphson method is an iterative algorithm used to find roots of an equation: f(x) = 0

    Starting from an initial guess $x_0$, the method repeatedly applies:

    $x_{n+1} = x_n - \frac{f(x_n)}{f'(x_n)}$

- **Graphical visualization using Matplotlib**

    I use Matplotlib to visually represents the numerical methods. Each function is plotted with additional graphical elements such as trapezoids for numerical integration, tangent line for numerical differentiation and iterative convergence steps for Newton-Raphson method. The plots are embedded directly inside the application window using 'FigureCanvasTkAgg'.
- **Simple and interactive GUI using Tkinter**

    The GUI is build using Tkinter and organised into seperate frames for integration, differentiation and root-finding. Radio buttons allow the user to switch between methods.

### Technologies Used
- Python 3
- Numpy
- Sympy
- Matplotlib
- Tkinter
- pytest (for testing)

### How to Run the Project
One can either type "python project.py" by making current directory same as where program is stored or press "F5" after opening the file. User should make sure Tkinter is installed.

### Included Tests
- test_safe_sympy_expr_valid() : It checks wheather a valid string expression is Safely converted into a sympy expression.
- test_sympy_to_lambda() : It verifies that a Sympy expression is correctly converted into a callable Python function.
- test_trapezoidal_simple_function() : It tests the trapezoidal rule on a simple linear function.
- test_trapezoidal_constant() : It confirms the trapezoidal rule correctly integrates a constant function.
- test_trapezoidal_invalid_n() : It ensures the trapezoidal rule raises an error when the number of intervals is invalid (n=0)
- test_derivative_polynomial() : It checks the finite difference method correctly approximates the derivative of a polynomial function.
- test_derivative_sin() : Verifies that finite difference derivation of sin(x) at zero is computed correctly.
- test_newton_raphson_converges() : Ensures the Newton-Raphson method converges to the correct root for a well behaved function.
- test_newton_raphson_zero_derivative() : Confirms that the Newton-Raphson method raises an error when the derivation becomes zero.

### Limitations
- It supports only basic numerical methods.
- When I run my project locally, my operating system provides GUI backend, so Tkinter can create a native window (Numerical Maths Visualizer). But CS50 codespace runs on a remote server and streams the terminal in browser. There's no native display server (X11 / Wayland), so tkinter fail silently and the window simply doesn't appear. So user should make sure Tkinter is installed.
