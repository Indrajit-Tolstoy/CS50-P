import sys
import tkinter as tk
from tkinter import ttk, messagebox

import matplotlib
matplotlib.use("TkAgg")

from matplotlib.backends.backend_tkagg import FigureCanvasTkAgg
import matplotlib.pyplot as plt
import sympy as sp

from numerical_methods import (
    safe_sympy_expr,
    sympy_to_lambda,
    trapezoidal_rule,
    finite_difference_derivative,
    newton_raphson,
)

from plots import (
    plot_trapezoids, 
    plot_derivative,
    plot_newton_iteration,
)
 

# ---------------- Frames ---------------- 

class IntegrationFrame(ttk.Frame):
    def __init__(self, master):
        super().__init__(master, padding=10)

        ttk.Label(self, text="f(x) =").grid(row=0, column=0)
        self.expr = ttk.Entry(self, width=30)
        self.expr.insert(0, "sin(x)")
        self.expr.grid(row=0, column=1)
 
        ttk.Label(self, text="a =").grid(row=1, column=0)
        self.a = ttk.Entry(self)
        self.a.insert(0, "0")
        self.a.grid(row=1, column=1)

        ttk.Label(self, text="b =").grid(row=2, column=0)
        self.b = ttk.Entry(self)
        self.b.insert(0, "3.14")
        self.b.grid(row=2, column=1)

        ttk.Label(self, text="n =").grid(row=3, column=0)
        self.n = ttk.Entry(self)
        self.n.insert(0, "8")
        self.n.grid(row=3, column=1)

        ttk.Button(self, text="Compute", command=self.compute).grid(
            row=4, column=0, columnspan=2
        )

        self.result = tk.StringVar(value="Integral = ?")
        ttk.Label(self, textvariable=self.result).grid(row=5, column=0, columnspan=2)

        self.fig, self.ax = plt.subplots(figsize=(5, 3))
        self.canvas = FigureCanvasTkAgg(self.fig, self)
        self.canvas.get_tk_widget().grid(row=6, column=0, columnspan=2)

    def compute(self):
        try:
            self.ax.clear()

            expr = safe_sympy_expr(self.expr.get())
            f = sympy_to_lambda(expr)
            a, b = float(self.a.get()), float(self.b.get())
            n = int(self.n.get())

            val, xs, ys = trapezoidal_rule(f, a, b, n)
            self.result.set(f"Integral ≈ {val:.6f}")

            plot_trapezoids(self.ax, xs, ys, n)
            self.canvas.draw_idle()

        except Exception as e:
            messagebox.showerror("Error", str(e))


class DifferentiationFrame(ttk.Frame):
    def __init__(self, master):
        super().__init__(master, padding=10)

        ttk.Label(self, text="f(x) =").grid(row=0, column=0)
        self.expr = ttk.Entry(self, width=30)
        self.expr.insert(0, "x**3 - 2*x + 1")
        self.expr.grid(row=0, column=1)

        ttk.Label(self, text="x₀ =").grid(row=1, column=0)
        self.x0 = ttk.Entry(self)
        self.x0.insert(0, "1")
        self.x0.grid(row=1, column=1)

        ttk.Label(self, text="h =").grid(row=2, column=0)
        self.h = ttk.Entry(self)
        self.h.insert(0, "1e-5")
        self.h.grid(row=2, column=1)

        ttk.Button(self, text="Compute", command=self.compute).grid(
            row=3, column=0, columnspan=2
        )

        self.result = tk.StringVar(value="Derivative = ?")
        ttk.Label(self, textvariable=self.result).grid(row=4, column=0, columnspan=2)

        self.fig, self.ax = plt.subplots(figsize=(5, 3))
        self.canvas = FigureCanvasTkAgg(self.fig, self)
        self.canvas.get_tk_widget().grid(row=5, column=0, columnspan=2)

    def compute(self):
        try:
            self.ax.clear()

            expr = safe_sympy_expr(self.expr.get())
            f = sympy_to_lambda(expr)
            x0 = float(self.x0.get())
            h = float(self.h.get())

            slope = finite_difference_derivative(f, x0, h)
            self.result.set(f"f'({x0}) ≈ {slope:.6f}")

            plot_derivative(self.ax, f, x0, slope)
            self.canvas.draw_idle()

        except Exception as e:
            messagebox.showerror("Error", str(e))


class NewtonFrame(ttk.Frame):
    def __init__(self, master):
        super().__init__(master, padding=10)

        ttk.Label(self, text="f(x) =").grid(row=0, column=0)
        self.expr = ttk.Entry(self, width=30)
        self.expr.insert(0, "cos(x) - x")
        self.expr.grid(row=0, column=1)

        ttk.Label(self, text="x₀ =").grid(row=1, column=0)
        self.x0 = ttk.Entry(self)
        self.x0.insert(0, "0.5")
        self.x0.grid(row=1, column=1)

        ttk.Button(self, text="Run", command=self.run).grid(
            row=2, column=0, columnspan=2
        )

        self.fig, self.ax = plt.subplots(figsize=(5, 3))
        self.canvas = FigureCanvasTkAgg(self.fig, self)
        self.canvas.get_tk_widget().grid(row=3, column=0, columnspan=2)

    def run(self):
        try:
            self.ax.clear()

            expr = safe_sympy_expr(self.expr.get())
            f = sympy_to_lambda(expr)
            df = sympy_to_lambda(sp.diff(expr, sp.Symbol("x")))

            xs, fxs = [], []

            for _, xn, fxn, dfxn, xn1 in newton_raphson(
                f, df, float(self.x0.get())
            ):
                xs.append(xn)
                fxs.append(fxn)

                plot_newton_iteration(
                    self.ax, self.expr.get(), xs, fxs, xn, fxn, dfxn, xn1
                )
                self.canvas.draw_idle()
                self.update_idletasks()
                self.after(300)

        except Exception as e:
            messagebox.showerror("Error", str(e))


# ---------------- App ----------------

class NumericalMethodsApp(tk.Tk):
    def __init__(self):
        super().__init__()
        self.title("Numerical Methods Visualiser")

        self.protocol("WM_DELETE_WINDOW", self.on_close)

        self.frames = {
            "integration": IntegrationFrame(self),
            "diff": DifferentiationFrame(self),
            "newton": NewtonFrame(self),
        }

        for f in self.frames.values():
            f.pack_forget()

        self.method = tk.StringVar(value="integration")

        for text, key in [
            ("Integration", "integration"),
            ("Differentiation", "diff"),
            ("Newton–Raphson", "newton"),
        ]:
            ttk.Radiobutton(
                self,
                text=text,
                value=key,
                variable=self.method,
                command=self.show,
            ).pack(anchor="w")

        self.show()

    def show(self):
        for f in self.frames.values():
            f.pack_forget()
        self.frames[self.method.get()].pack()

    def on_close(self):
        plt.close("all")
        self.quit()
        self.destroy()
        sys.exit(0)


if __name__ == "__main__":
    NumericalMethodsApp().mainloop()
