# Name: Arif Ansari | ERP:- 10268
"""Practical 22: Predict rain from humidity and temperature (Naive Bayes)."""

# (humidity, temperature, weather)
DATA = [
    ("high", "low", "rain"), ("high", "mild", "rain"), ("high", "low", "rain"),
    ("high", "high", "rain"), ("normal", "mild", "rain"),
    ("normal", "high", "sunny"), ("normal", "mild", "sunny"),
    ("low", "high", "sunny"), ("low", "mild", "sunny"), ("high", "high", "sunny"),
]


def predict(humidity, temperature):
    scores = {}
    for label in ("rain", "sunny"):
        rows = [r for r in DATA if r[2] == label]
        score = len(rows) / len(DATA)
        for i, value in enumerate((humidity, temperature)):
            options = {r[i] for r in DATA}
            matches = sum(r[i] == value for r in rows)
            score *= (matches + 1) / (len(rows) + len(options))  # Laplace smoothing
        scores[label] = score
    total = sum(scores.values())
    return {k: v / total for k, v in scores.items()}


if __name__ == "__main__":
    for obs in [("high", "low"), ("low", "high"), ("normal", "mild")]:
        probs = predict(*obs)
        best = max(probs, key=probs.get)
        print(f"humidity={obs[0]}, temp={obs[1]} -> {best} ({probs[best]:.2%})")
