from pathlib import Path

from fastapi import FastAPI, HTTPException
from fastapi.staticfiles import StaticFiles
from pydantic import BaseModel

app = FastAPI()

# Demo user only. Never store real passwords like this.
USERS = {"demo": "demo123"}


class LoginRequest(BaseModel):
    username: str
    password: str


class LoginResponse(BaseModel):
    message: str


@app.post("/api/login", response_model=LoginResponse)
def login(data: LoginRequest):
    if USERS.get(data.username) != data.password:
        raise HTTPException(status_code=401, detail="wrong username or password")
    return {"message": "Welcome " + data.username}


app.mount("/", StaticFiles(directory=Path(__file__).parent.parent / "frontend", html=True), name="frontend")
