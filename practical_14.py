courses = {
    "Artificial Intelligence": {"python", "math"},
    "Web Development": {"html", "javascript"},
    "Data Science": {"python", "statistics"},
    "Computer Graphics": {"math", "design"},
}

def recommend(interests):
    return sorted(((name, len(skills & set(interests)))
                   for name, skills in courses.items() if skills & set(interests)),
                  key=lambda item: (-item[1], item[0]))

if __name__ == "__main__":
    for name, matches in recommend({"python", "math"}):
        print(name, "matching skills:", matches)
