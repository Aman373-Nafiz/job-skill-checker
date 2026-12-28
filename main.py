from fastapi import FastAPI
from pydantic import BaseModel
from skills import find_skills,compare

app = FastAPI()
# Default route
@app.get("/")
def home():
    return {"message": "Job Skill Checker is running"}

# What the user sends to us
class CheckRequest(BaseModel):
    posting: str
    my_skills: list[str]

#Endpoint to check if the data is posted
@app.post("/check")
def check_job(request: CheckRequest):
    job_skills = find_skills(request.posting)
    return compare(job_skills, request.my_skills)