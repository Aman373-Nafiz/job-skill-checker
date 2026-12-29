from fastapi import FastAPI
from pydantic import BaseModel

from database import create_table, save_check, get_history, get_top_missing
from skills import compare, find_skills

app = FastAPI()
create_table()


# What the user sends to us
class CheckRequest(BaseModel):
    posting: str
    my_skills: list[str]


@app.get("/")
def home():
    return {"message": "Job Skill Checker is running"}


# Compare a job posting with the user's skills and save the result
@app.post("/check")
def check_job(request: CheckRequest):
    job_skills = find_skills(request.posting)
    result = compare(job_skills, request.my_skills)
    save_check(result)
    return result

# Show all past checks, newest first
@app.get("/history")
def history():
    return get_history()

# Show the skills you are missing most often
@app.get("/top-missing")
def top_missing():
    return get_top_missing()