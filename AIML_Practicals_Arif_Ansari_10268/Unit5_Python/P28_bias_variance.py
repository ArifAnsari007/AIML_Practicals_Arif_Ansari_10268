# Name: Arif Ansari | ERP:- 10268
"""Practical 28: Bias-Variance tradeoff by varying decision tree depth."""
from sklearn.datasets import make_moons
from sklearn.model_selection import train_test_split
from sklearn.tree import DecisionTreeClassifier

X, y = make_moons(n_samples=400, noise=0.35, random_state=42)
X_train, X_test, y_train, y_test = train_test_split(
    X, y, test_size=0.3, random_state=42)

print("Depth  Train accuracy  Test accuracy")
for depth in (1, 2, 3, 5, 8, 12, None):
    model = DecisionTreeClassifier(max_depth=depth, random_state=42)
    model.fit(X_train, y_train)
    print(f"{str(depth):5}  {model.score(X_train, y_train):14.3f}  "
          f"{model.score(X_test, y_test):13.3f}")

print("\nShallow tree: high bias (underfits).")
print("Very deep tree: high variance (high train, lower test accuracy).")
