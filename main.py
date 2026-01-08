from fastapi import FastAPI
from pydantic import BaseModel

app = FastAPI()

class Bug(BaseModel):
    title: str
    description: str

bugs = []

@app.get("/")
def home():
    return {"message": "Bug Tracker is running 🚀"}

# 👉 THIS CREATES: POST /bugs
@app.post("/bugs")
def create_bug(bug: Bug):
    bugs.append(bug)
    return {
        "message": "Bug reported successfully",
        "bug": bug
    }

# 👉 THIS CREATES: GET /bugs
@app.get("/bugs")
def get_bugs():
    return bugs