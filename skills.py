import re

# Skills the app can recognise
KNOWN_SKILLS = [
    "python", "java", "javascript", "typescript", "kotlin", "dart",
    "haskell", "rust", "php", "sql", "html", "css",
    "flutter", "react", "angular", "django", "flask", "fastapi",
    "spring boot", "laravel", "node.js",
    "mysql", "postgresql", "mongodb", "firebase",
    "docker", "kubernetes", "git", "linux", "aws", "azure",
]


def find_skills(text):
    found = []
    text = text.lower()
    for skill in KNOWN_SKILLS:
        # \b means the edge of a word, so "java" won't match "javascript"
        pattern = r"\b" + re.escape(skill) + r"\b"
        if re.search(pattern, text):
            found.append(skill)
    return found


def compare(job_skills, my_skills):
    # Make "Python " and "python" count as the same skill
    my_skills = [skill.lower().strip() for skill in my_skills]

    matched = []
    missing = []
    for skill in job_skills:
        if skill in my_skills:
            matched.append(skill)
        else:
            missing.append(skill)

    # Avoid dividing by zero when no skills were found
    if len(job_skills) == 0:
        score = 0
    else:
        score = len(matched) / len(job_skills) * 100

    return {
        "matched": matched,
        "missing": missing,
        "score": round(score),
    }

def split_skills(text):
    if text == "":
        return []
    return text.split(",")