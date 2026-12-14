#!/usr/bin/env python3
"""DAA 2: Huffman Encoding (Greedy Strategy)."""

import heapq
import sys


class Node:
    def __init__(self, freq, char=None, left=None, right=None):
        self.freq, self.char = freq, char
        self.left, self.right = left, right

    def __lt__(self, other):
        return self.freq < other.freq


def print_codes(node, code=""):
    if node.char is not None:
        print(node.char, node.freq, code or "0")
        return
    print_codes(node.left, code + "0")
    print_codes(node.right, code + "1")


def main():
    chars = input("Characters (space separated): ").split()
    freqs = list(map(int, input("Frequencies: ").split()))

    if not chars or len(chars) != len(freqs):
        print("Error: provide equal non-empty lists of characters and frequencies.")
        sys.exit(1)

    heap = [Node(f, c) for c, f in zip(chars, freqs)]
    heapq.heapify(heap)

    while len(heap) > 1:
        left = heapq.heappop(heap)
        right = heapq.heappop(heap)
        heapq.heappush(heap, Node(left.freq + right.freq, None, left, right))

    print("Char Freq Code")
    print_codes(heap[0])


if __name__ == "__main__":
    main()
