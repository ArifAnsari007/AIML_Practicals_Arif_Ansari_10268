# Name: Arif Ansari | ERP:- 10268
"""Practical 19: Bayes' Theorem for a medical diagnosis."""

prior = 0.01        # P(D)
sensitivity = 0.95  # P(+|D)
specificity = 0.90  # P(-|not D)

p_pos = sensitivity * prior + (1 - specificity) * (1 - prior)
post_pos = sensitivity * prior / p_pos
post_neg = (1 - sensitivity) * prior / (1 - p_pos)

print(f"P(positive)            = {p_pos:.4f}")
print(f"P(disease | positive)  = {post_pos:.4f}")
print(f"P(disease | negative)  = {post_neg:.4f}")
