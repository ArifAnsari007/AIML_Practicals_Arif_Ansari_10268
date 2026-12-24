# Name: Arif Ansari | ERP:- 10268
"""Practical 15: Resolution refutation with unification in First Order Logic.

Theorem: All men are mortal. Socrates is a man. Therefore Socrates is mortal.
A literal is (sign, predicate, args). Variables start with '?'.
"""
from itertools import count

_ids = count()


def is_var(t):
    return isinstance(t, str) and t.startswith("?")


def walk(t, s):
    while is_var(t) and t in s:
        t = s[t]
    return t


def unify(x, y, s):
    x, y = walk(x, s), walk(y, s)
    if x == y:
        return s
    if is_var(x):
        return {**s, x: y}
    if is_var(y):
        return {**s, y: x}
    return None  # two different constants (function symbols are not used)


def rename(clause):
    n = next(_ids)
    return [(sg, p, tuple(f"{a}_{n}" if is_var(a) else a for a in args))
            for sg, p, args in clause]


def resolve(c1, c2):
    c1, c2 = rename(c1), rename(c2)
    for i, (s1, p1, a1) in enumerate(c1):
        for j, (s2, p2, a2) in enumerate(c2):
            if p1 != p2 or s1 == s2 or len(a1) != len(a2):
                continue
            sub = {}
            for x, y in zip(a1, a2):
                sub = unify(x, y, sub)
                if sub is None:
                    break
            if sub is None:
                continue
            rest = c1[:i] + c1[i + 1:] + c2[:j] + c2[j + 1:]
            new = [(sg, p, tuple(walk(a, sub) for a in args)) for sg, p, args in rest]
            yield list(dict.fromkeys(new)), sub


def show(clause):
    return " v ".join(f"{'' if s else '~'}{p}({', '.join(a)})"
                      for s, p, a in clause) or "EMPTY CLAUSE"


def prove(kb, negated_goal, limit=500):
    clauses = [list(c) for c in kb] + [negated_goal]
    frontier = [negated_goal]
    while frontier and limit > 0:
        current = frontier.pop(0)
        for other in list(clauses):
            for new, sub in resolve(current, other):
                limit -= 1
                print(f"[{show(current)}] + [{show(other)}] => {show(new)}")
                if not new:
                    return True
                if new not in clauses:
                    clauses.append(new)
                    frontier.append(new)
    return False


if __name__ == "__main__":
    kb = [
        [(False, "Man", ("?x",)), (True, "Mortal", ("?x",))],
        [(True, "Man", ("Socrates",))],
    ]
    negated = [(False, "Mortal", ("Socrates",))]
    print("Theorem proved" if prove(kb, negated) else "Could not prove")
