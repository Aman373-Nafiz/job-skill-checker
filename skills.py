import re

KNOWN_SKILLS = ["python", "java", "javascript", "docker", "sql", "flutter"]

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