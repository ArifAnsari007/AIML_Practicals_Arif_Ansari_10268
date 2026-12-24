# Name: Arif Ansari | ERP:- 10268
"""Practical 26: Min-Max Scaling and Standardization."""
import pandas as pd
from sklearn.preprocessing import MinMaxScaler, StandardScaler

df = pd.DataFrame({"age": [18, 22, 25, 30, 45],
                   "salary": [15000, 25000, 32000, 50000, 90000]})

print("Original:\n", df)
for name, scaler in (("Min-Max", MinMaxScaler()), ("Standardized", StandardScaler())):
    scaled = pd.DataFrame(scaler.fit_transform(df), columns=df.columns)
    print(f"\n{name}:\n", scaled.round(3))
