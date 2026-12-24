# Name: Arif Ansari | ERP:- 10268
"""Practical 17: Rule-based Legal Eligibility Checker (simplified rules, India)."""


def check(age, citizen=True, has_learner_licence=False):
    return {
        "Voting": age >= 18 and citizen,
        "Driving (car, permanent licence)": age >= 18 and has_learner_licence,
        "Adult employment": age >= 18,
    }


def ask_int(prompt, default):
    while True:
        text = input(f"{prompt} [{default}]: ").strip() or str(default)
        if text.isdigit():
            return int(text)
        print("Please enter a whole number.")


def ask_yes(prompt):
    return input(f"{prompt} (y/n) [y]: ").strip().lower() in ("", "y", "yes")


if __name__ == "__main__":
    age = ask_int("Age", 20)
    result = check(age, ask_yes("Indian citizen?"), ask_yes("Hold a learner's licence?"))
    for name, ok in result.items():
        print(f"{name}: {'Eligible' if ok else 'Not eligible'}")
