# Name: Arif Ansari | ERP:- 10268
"""Practical 21: Uncertain reasoning with certainty (confidence) factors."""

# (evidence needed, conclusion, confidence of the rule)
RULES = [
    ({"fever", "cough"}, "flu", 0.7),
    ({"body_ache"}, "flu", 0.5),
    ({"sneezing"}, "cold", 0.6),
    ({"cough"}, "cold", 0.3),
]


def combine(a, b):
    """Combine two positive certainty factors."""
    return a + b * (1 - a)


def infer(evidence):
    """evidence: {symptom: confidence between 0 and 1}"""
    result = {}
    for needed, conclusion, rule_cf in RULES:
        if needed <= evidence.keys():
            cf = min(evidence[s] for s in needed) * rule_cf
            result[conclusion] = combine(result.get(conclusion, 0), cf)
    return result


if __name__ == "__main__":
    observed = {"fever": 0.9, "cough": 0.8, "body_ache": 0.6, "sneezing": 0.4}
    print("Evidence:", observed)
    for name, cf in sorted(infer(observed).items(), key=lambda x: -x[1]):
        print(f"{name}: confidence = {cf:.3f}")
