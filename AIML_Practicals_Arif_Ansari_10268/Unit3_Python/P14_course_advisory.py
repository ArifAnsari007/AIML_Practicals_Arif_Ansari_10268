# Name: Arif Ansari | ERP:- 10268
"""Practical 14: University Course Advisory system."""

COURSES = {
    "Machine Learning": {"python", "maths", "ai", "data"},
    "Web Development": {"html", "javascript", "design", "web"},
    "Cyber Security": {"networking", "linux", "security"},
    "Data Analytics": {"data", "statistics", "excel", "python"},
    "Cloud Computing": {"networking", "linux", "cloud"},
}


def recommend(interests, top=3):
    interests = {i.strip().lower() for i in interests}
    scored = [(len(interests & tags), name, sorted(interests & tags))
              for name, tags in COURSES.items()]
    scored.sort(key=lambda s: (-s[0], s[1]))
    return [s for s in scored if s[0] > 0][:top]


if __name__ == "__main__":
    text = input("Enter interests/skills (comma separated) [python, data, ai]: ")
    result = recommend((text or "python, data, ai").split(","))
    if not result:
        print("No matching elective found.")
    for score, name, matched in result:
        print(f"{name}: matched {score} ({', '.join(matched)})")
