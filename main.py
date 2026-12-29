from pathlib import Path

from fastapi import FastAPI
from fastapi.responses import FileResponse
from pydantic import BaseModel

from database import create_table, get_history, get_top_missing, save_check
from skills import KNOWN_SKILLS, compare, find_skills

app = FastAPI()
create_table()


# What the user sends to us
class CheckRequest(BaseModel):
    posting: str
    my_skills: list[str]


# Show the web page
@app.get("/")
def home():
    return FileResponse(Path(__file__).parent / "static" / "index.html")


# Send the list of skills the app knows
@app.get("/skills")
def skills():
    return KNOWN_SKILLS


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