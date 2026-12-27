from fastapi import FastAPI
from pydantic import BaseModel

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
    return {
        "posting_length": len(request.posting),
        "my_skills": request.my_skills,
    }