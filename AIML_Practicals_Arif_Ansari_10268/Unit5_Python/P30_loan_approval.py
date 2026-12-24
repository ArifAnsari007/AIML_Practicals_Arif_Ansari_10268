# Name: Arif Ansari | ERP:- 10268
"""Practical 30: Rule-based Loan Approval with precision, recall and F1."""

# (monthly income, credit score, existing EMI, actual decision: 1 = approved)
DATA = [
    (60000, 780, 5000, 1), (25000, 620, 8000, 0), (45000, 710, 10000, 1),
    (80000, 690, 20000, 1), (30000, 750, 18000, 0), (55000, 580, 5000, 0),
    (40000, 720, 6000, 1), (35000, 705, 9000, 0), (70000, 800, 40000, 0),
    (28000, 730, 4000, 1),
]


def approve(income, score, emi):
    return int(income >= 30000 and score >= 700 and emi / income <= 0.4)


def evaluate(data):
    tp = fp = fn = tn = 0
    for income, score, emi, actual in data:
        pred = approve(income, score, emi)
        tp += pred == 1 and actual == 1
        fp += pred == 1 and actual == 0
        fn += pred == 0 and actual == 1
        tn += pred == 0 and actual == 0
    precision = tp / (tp + fp) if tp + fp else 0
    recall = tp / (tp + fn) if tp + fn else 0
    f1 = 2 * precision * recall / (precision + recall) if precision + recall else 0
    return (tp, tn, fp, fn), precision, recall, f1


if __name__ == "__main__":
    (tp, tn, fp, fn), precision, recall, f1 = evaluate(DATA)
    print(f"TP={tp} TN={tn} FP={fp} FN={fn}")
    print(f"Precision={precision:.3f} Recall={recall:.3f} F1-score={f1:.3f}")
