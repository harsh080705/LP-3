#!/usr/bin/env python3
"""ML 4: Gradient Descent to find local minimum of y = (x + 3)^2."""

import os
import sys

import matplotlib


def has_display():
    if sys.platform == "win32":
        return True
    return bool(os.environ.get("DISPLAY") or os.environ.get("WAYLAND_DISPLAY"))


if not has_display():
    matplotlib.use("Agg")

import matplotlib.pyplot as plt
import numpy as np


def main():
    f = lambda x: (x + 3) ** 2
    grad = lambda x: 2 * (x + 3)

    x = 2.0
    lr = 0.1
    history = [x]

    for _ in range(1000):
        step = lr * grad(x)
        if abs(step) < 1e-6:
            break
        x = x - step
        history.append(x)

    print("Local minimum at x =", x)
    print("Value of y =", f(x))
    print("Iterations:", len(history) - 1)

    xs = np.linspace(-8, 3, 100)
    plt.figure(figsize=(8, 5))
    plt.plot(xs, f(xs), label="y = (x + 3)^2")
    plt.scatter(history, [f(v) for v in history], c="red", zorder=5, label="GD steps")
    plt.xlabel("x")
    plt.ylabel("y")
    plt.title("Gradient Descent Optimization")
    plt.legend()
    plt.tight_layout()
    plt.savefig("gradient_descent.png", dpi=150)
    print("Saved plot: gradient_descent.png")
    if has_display() and matplotlib.get_backend().lower() != "agg":
        plt.show()
    plt.close()


if __name__ == "__main__":
    main()
