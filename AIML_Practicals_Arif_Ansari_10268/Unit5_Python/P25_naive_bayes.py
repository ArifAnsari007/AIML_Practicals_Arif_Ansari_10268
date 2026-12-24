# Name: Arif Ansari | ERP:- 10268
"""Practical 25: Naive Bayes classifier using NumPy (Play Tennis style data)."""
import numpy as np

# columns: outlook, windy, play
data = np.array([
    ["sunny", "no", "no"], ["sunny", "yes", "no"], ["overcast", "no", "yes"],
    ["rainy", "no", "yes"], ["rainy", "no", "yes"], ["rainy", "yes", "no"],
    ["overcast", "yes", "yes"], ["sunny", "no", "no"], ["sunny", "no", "yes"],
    ["rainy", "no", "yes"],
])
X, y = data[:, :-1], data[:, -1]


def predict(sample):
    scores = {}
    for label in np.unique(y):
        rows = X[y == label]
        score = len(rows) / len(X)
        for i, value in enumerate(sample):
            k = len(np.unique(X[:, i]))
            score *= (np.sum(rows[:, i] == value) + 1) / (len(rows) + k)
        scores[str(label)] = score
    total = sum(scores.values())
    return {k: round(float(v / total), 4) for k, v in scores.items()}


if __name__ == "__main__":
    for sample in (["sunny", "yes"], ["overcast", "no"]):
        probs = predict(sample)
        print(sample, probs, "-> play =", max(probs, key=probs.get))
