# Name: Arif Ansari | ERP:- 10268
"""Practical 13: Blocks World - represent states and check their validity."""


def check_state(blocks, on, on_table):
    """on is a list of (top, bottom) pairs. Returns a list of errors."""
    errors = []
    tops = [t for t, _ in on]
    bottoms = [b for _, b in on]
    for x in blocks:
        supports = tops.count(x) + (1 if x in on_table else 0)
        if supports != 1:
            errors.append(f"{x} must be on exactly one thing (found {supports})")
        if bottoms.count(x) > 1:
            errors.append(f"more than one block is on {x}")
    below = dict(on)
    for x in blocks:
        seen = set()
        while x in below:
            if x in seen:
                errors.append(f"cycle involving {x}")
                break
            seen.add(x)
            x = below[x]
    return errors


def clear_blocks(blocks, on):
    return sorted(set(blocks) - {b for _, b in on})


if __name__ == "__main__":
    blocks = ["A", "B", "C"]
    states = {
        "State 1": ([("A", "B"), ("B", "C")], {"C"}),
        "State 2": ([("A", "B"), ("B", "A")], {"C"}),
        "State 3": ([("A", "C"), ("B", "C")], {"C"}),
    }
    for name, (on, table) in states.items():
        errors = check_state(blocks, on, table)
        print(f"{name}: on={on}, on_table={sorted(table)}")
        if errors:
            print("  INVALID:", "; ".join(sorted(set(errors))))
        else:
            print("  VALID. Clear blocks:", clear_blocks(blocks, on))
