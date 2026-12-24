# Name: Arif Ansari | ERP:- 10268
"""Practical 20: Burglary-Alarm Bayesian Network using probability tables."""
from itertools import product

NAMES = ["B", "E", "A", "J", "M"]
P_B, P_E = 0.001, 0.002
P_A = {(True, True): 0.95, (True, False): 0.94,
       (False, True): 0.29, (False, False): 0.001}
P_J = {True: 0.90, False: 0.05}
P_M = {True: 0.70, False: 0.01}


def p(prob, value):
    return prob if value else 1 - prob


def joint(b, e, a, j, m):
    return (p(P_B, b) * p(P_E, e) * p(P_A[b, e], a)
            * p(P_J[a], j) * p(P_M[a], m))


def query(var, evidence):
    totals = {True: 0.0, False: 0.0}
    for values in product([True, False], repeat=5):
        world = dict(zip(NAMES, values))
        if all(world[k] == v for k, v in evidence.items()):
            totals[world[var]] += joint(*values)
    return totals[True] / (totals[True] + totals[False])


if __name__ == "__main__":
    print(f"P(J, M, A, not B, not E) = {joint(False, False, True, True, True):.6f}")
    print(f"P(B | J, M) = {query('B', {'J': True, 'M': True}):.4f}")
    print(f"P(E | J, M) = {query('E', {'J': True, 'M': True}):.4f}")
