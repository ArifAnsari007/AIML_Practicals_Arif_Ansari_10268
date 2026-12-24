# Name: Arif Ansari | ERP:- 10268
"""Practical 24: Alpha-Beta Pruning compared with plain Min-Max."""
import math

TREE = [[[3, 5], [6, 9]], [[1, 2], [0, -1]], [[7, 4], [8, 6]]]


def minimax(node, maximising, visited):
    if isinstance(node, int):
        visited.append(node)
        return node
    values = [minimax(c, not maximising, visited) for c in node]
    return max(values) if maximising else min(values)


def alphabeta(node, maximising, visited, alpha=-math.inf, beta=math.inf):
    if isinstance(node, int):
        visited.append(node)
        return node
    best = -math.inf if maximising else math.inf
    for child in node:
        value = alphabeta(child, not maximising, visited, alpha, beta)
        if maximising:
            best = max(best, value)
            alpha = max(alpha, best)
        else:
            best = min(best, value)
            beta = min(beta, best)
        if beta <= alpha:
            break
    return best


if __name__ == "__main__":
    for name, fn in (("Min-Max", minimax), ("Alpha-Beta", alphabeta)):
        leaves = []
        value = fn(TREE, True, leaves)
        print(f"{name:10}: value = {value}, leaves evaluated = {len(leaves)}")
