#!/usr/bin/env python3
"""DAA 1: Fibonacci Numbers (Iterative and Recursive)."""

import sys


def fib_iterative(n):
    a, b = 0, 1
    steps = 1
    for _ in range(n):
        a, b = b, a + b
        steps += 1
    return a, steps


steps_rec = 0


def fib_recursive(n):
    global steps_rec
    steps_rec += 1
    if n <= 1:
        return n
    return fib_recursive(n - 1) + fib_recursive(n - 2)


def main():
    n = int(input("Enter n: "))
    if n < 0:
        print("Error: n must be a non-negative integer.")
        sys.exit(1)

    value, steps = fib_iterative(n)
    print("Iterative:", value, "| steps:", steps)

    if n > 35:
        print("Note: recursive Fibonacci for n > 35 may take a while...")
    print("Recursive:", fib_recursive(n), "| calls:", steps_rec)


if __name__ == "__main__":
    main()
