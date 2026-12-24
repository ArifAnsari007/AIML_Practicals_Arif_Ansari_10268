# Name: Arif Ansari | ERP:- 10268
"""Practical 27: Predict exam result from attendance and internal marks."""
from sklearn.tree import DecisionTreeClassifier

# [attendance %, internal marks out of 30]
X = [[95, 28], [85, 22], [75, 18], [80, 25], [90, 15], [60, 20],
     [50, 10], [70, 8], [40, 22], [65, 9], [88, 27], [55, 12]]
y = ["Pass", "Pass", "Pass", "Pass", "Pass", "Fail",
     "Fail", "Fail", "Fail", "Fail", "Pass", "Fail"]

model = DecisionTreeClassifier(max_depth=3, random_state=42).fit(X, y)

if __name__ == "__main__":
    for student in [[92, 24], [58, 14], [78, 20]]:
        print(f"attendance={student[0]}%, internal={student[1]} -> "
              f"{model.predict([student])[0]}")
