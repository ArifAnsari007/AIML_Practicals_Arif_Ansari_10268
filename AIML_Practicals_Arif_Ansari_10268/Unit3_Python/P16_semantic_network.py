# Name: Arif Ansari | ERP:- 10268
"""Practical 16: Semantic Network with Forward Chaining."""

FACTS = {
    ("canary", "is_a", "bird"),
    ("bird", "is_a", "animal"),
    ("bird", "has", "wings"),
    ("bird", "can", "fly"),
    ("animal", "can", "breathe"),
    ("tweety", "is_a", "canary"),
}


def forward_chain(facts):
    facts = set(facts)
    while True:
        new = set()
        for x, r1, y in facts:
            if r1 != "is_a":
                continue
            for y2, r2, z in facts:
                if y == y2:  # inheritance through is_a
                    new.add((x, r2, z))
        new -= facts
        if not new:
            return facts
        facts |= new


if __name__ == "__main__":
    result = forward_chain(FACTS)
    print("Inferred facts:")
    for fact in sorted(result - FACTS):
        print("  ", *fact)
