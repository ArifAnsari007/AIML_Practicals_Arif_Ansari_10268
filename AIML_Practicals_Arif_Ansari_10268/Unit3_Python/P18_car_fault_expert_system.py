# Name: Arif Ansari | ERP:- 10268
"""Practical 18: Expert System for car fault diagnosis using IF-THEN rules."""

QUESTIONS = {
    "no_start": "Does the car fail to start",
    "lights_dim": "Are the headlights dim or dead",
    "clicking": "Do you hear a clicking sound",
    "cranks": "Does the engine crank but not fire",
    "fuel_empty": "Is the fuel gauge on empty",
    "overheating": "Is the engine overheating",
    "coolant_low": "Is the coolant level low",
}

RULES = [
    ({"no_start", "lights_dim"}, "Battery is flat: charge or replace it."),
    ({"no_start", "clicking"}, "Weak battery or starter fault: check terminals."),
    ({"cranks", "fuel_empty"}, "Out of fuel: refill the tank."),
    ({"overheating", "coolant_low"}, "Coolant low: top up when cold and check leaks."),
]


def diagnose(symptoms):
    return [advice for needed, advice in RULES if needed <= symptoms]


if __name__ == "__main__":
    yes = {key for key, q in QUESTIONS.items()
           if input(f"{q}? (y/n): ").strip().lower().startswith("y")}
    for line in diagnose(yes) or ["No rule matched: please visit a mechanic."]:
        print("->", line)
