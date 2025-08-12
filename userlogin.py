"""5. User Login Mock API (No Auth DB)
 
Description: A simple login API that accepts a username & password and returns success or failure based on hardcoded values.
 
Features:
 
POST endpoint for login.
 
Validate against a hardcoded username/password.
 
Return success token if correct, error message if wrong."""

from fastapi import FastAPI, HTTPException
from pydantic import BaseModel

app = FastAPI()

HARDCODED_USERNAME = "navee"
HARDCODED_PASSWORD = "navee123"

class LoginRequest(BaseModel):
    username: str
    password: str

@app.post("/login")
def login(request: LoginRequest):
    if request.username == HARDCODED_USERNAME and request.password == HARDCODED_PASSWORD:
        
        return {"message": "Login successful", "token": "fake-jwt-token-12345"}
    else:
        raise HTTPException(status_code=401, detail="Invalid username or password")
