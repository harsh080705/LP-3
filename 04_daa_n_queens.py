#!/usr/bin/env python3
"""DAA 4: 8 Queens with first queen placed (Backtracking)."""

import sys

N = 8


def is_safe(board, row, col):
    for r, c in enumerate(board):
        if c != -1 and (c == col or abs(c - col) == abs(r - row)):
            return False
    return True


def solve(board, row):
    if row == N:
        return True
    if board[row] != -1:  # row of the first queen
        return solve(board, row + 1)
    for col in range(N):
        if is_safe(board, row, col):
            board[row] = col
            if solve(board, row + 1):
                return True
            board[row] = -1  # backtrack
    return False


def main():
    board = [-1] * N  # board[row] = column of the queen
    r = int(input("Row of first queen (0-7): "))
    c = int(input("Column of first queen (0-7): "))

    if not (0 <= r < N and 0 <= c < N):
        print("Error: row and column must be between 0 and 7.")
        sys.exit(1)

    board[r] = c

    if solve(board, 0):
        for row in range(N):
            print(" ".join("Q" if board[row] == col else "." for col in range(N)))
    else:
        print("No solution")


if __name__ == "__main__":
    main()
