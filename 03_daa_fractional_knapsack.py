#!/usr/bin/env python3
"""DAA 3: Fractional Knapsack (Greedy Method)."""

import sys


def main():
    n = int(input("Number of items: "))
    if n <= 0:
        print("Error: number of items must be positive.")
        sys.exit(1)

    items = []
    for i in range(n):
        value, weight = map(float, input(f"Value and weight of item {i + 1}: ").split())
        if weight <= 0:
            print("Error: weight must be positive.")
            sys.exit(1)
        items.append((value, weight))

    capacity = float(input("Capacity: "))
    if capacity < 0:
        print("Error: capacity must be non-negative.")
        sys.exit(1)

    items.sort(key=lambda x: x[0] / x[1], reverse=True)

    total = 0.0
    for value, weight in items:
        if capacity <= 0:
            break
        take = min(weight, capacity)
        total += value * (take / weight)
        capacity -= take
        print(f"Took {take} of item (value={value}, weight={weight})")

    print("Maximum value:", total)


if __name__ == "__main__":
    main()
