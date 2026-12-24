# Name: Arif Ansari | ERP:- 10268
"""Practical 23: Tic-Tac-Toe agent using Min-Max. You are O, computer is X.
Run with --demo to watch the computer play against itself."""
import sys
from functools import lru_cache

LINES = [(0, 1, 2), (3, 4, 5), (6, 7, 8), (0, 3, 6),
         (1, 4, 7), (2, 5, 8), (0, 4, 8), (2, 4, 6)]


def winner(b):
    for i, j, k in LINES:
        if b[i] != " " and b[i] == b[j] == b[k]:
            return b[i]
    return None


def moves(b):
    return [i for i, c in enumerate(b) if c == " "]


def play(b, i, p):
    return b[:i] + p + b[i + 1:]


@lru_cache(maxsize=None)
def minimax(b, player):
    w = winner(b)
    if w:
        return 1 if w == "X" else -1
    if not moves(b):
        return 0
    other = "O" if player == "X" else "X"
    values = [minimax(play(b, i, player), other) for i in moves(b)]
    return max(values) if player == "X" else min(values)


def best_move(b, player):
    other = "O" if player == "X" else "X"
    pick = max if player == "X" else min
    return pick(moves(b), key=lambda i: minimax(play(b, i, player), other))


def show(b):
    rows = [" | ".join(b[r + c] if b[r + c] != " " else str(r + c + 1)
                       for c in range(3)) for r in (0, 3, 6)]
    print("\n" + "\n---------\n".join(rows))


def main(demo):
    board, player = " " * 9, "X"
    while not winner(board) and moves(board):
        if demo or player == "X":
            i = best_move(board, player)
        else:
            show(board)
            text = input("Your move (1-9): ").strip()
            if not (text.isdigit() and int(text) - 1 in moves(board)):
                print("Invalid move, try again.")
                continue
            i = int(text) - 1
        board = play(board, i, player)
        player = "O" if player == "X" else "X"
    show(board)
    w = winner(board)
    print(f"{w} wins!" if w else "Draw!")


if __name__ == "__main__":
    main("--demo" in sys.argv)
