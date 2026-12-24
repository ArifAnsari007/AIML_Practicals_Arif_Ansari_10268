# Name: Arif Ansari | ERP:- 10268
"""Practical 29: Accuracy from a confusion matrix."""

actual = [1, 0, 1, 1, 0, 1, 0, 0, 1, 0, 1, 0]
predicted = [1, 0, 1, 0, 0, 1, 1, 0, 1, 0, 1, 0]

pairs = list(zip(actual, predicted))
tp, tn = pairs.count((1, 1)), pairs.count((0, 0))
fp, fn = pairs.count((0, 1)), pairs.count((1, 0))

print(f"TP={tp}  TN={tn}  FP={fp}  FN={fn}")
print(f"Accuracy = {(tp + tn) / len(pairs):.2%}")
