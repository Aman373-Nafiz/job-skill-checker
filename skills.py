import re

KNOWN_SKILLS = ["python", "java", "javascript", "typescript", "kotlin", "dart",
    "haskell", "rust", "php", "sql", "html", "css",
    "flutter", "react", "angular", "django", "flask", "fastapi",
    "spring boot", "laravel", "node.js",
    "mysql", "postgresql", "mongodb", "firebase",
    "docker", "kubernetes", "git", "linux", "aws", "azure",]

def find_skills(text):
    found = []
    text = text.lower()
    for skill in KNOWN_SKILLS:
        pattern = r"\b" + re.escape(skill) + r"\b"
        if re.search(pattern, text):
            found.append(skill)
    return found

print(find_skills("We need JavaScript"))
print(find_skills("We need Java and JavaScript"))
print(find_skills("We need a good driver"))

def compare(job_skills, my_skills):
    matched = []
    missing = []

    for skill in job_skills:
        if skill in my_skills:
            matched.append(skill)
        else:
            missing.append(skill)

    if len(job_skills) == 0:
        score = 0
    else:
        score = len(matched) / len(job_skills) * 100

    return {
        "matched": matched,
        "missing": missing,
        "score": round(score),
    }

print(compare(["python", "docker"], ["python", "flutter"]))
print(compare([], ["python"]))