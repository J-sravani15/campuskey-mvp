from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
import uuid

app = FastAPI()

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

sessions = {}

BASE_URL = "http://127.0.0.1:5501"

@app.post("/generate_qr")
def generate_qr(campus_id: str):
    challenge = str(uuid.uuid4())

    sessions[challenge] = {
        "campus_id": campus_id,
        "approved": False
    }

    return {
        "challenge": challenge,
        "qr_url": f"{BASE_URL}/frontend/mobile.html?challenge={challenge}"
    }

@app.post("/approve")
def approve(challenge: str):
    if challenge in sessions:
        sessions[challenge]["approved"] = True
        return {"status": "approved"}
    return {"status": "invalid"}

@app.get("/status")
def status(challenge: str):
    if challenge in sessions and sessions[challenge]["approved"]:
        return {"status": "success"}
    return {"status": "pending"}