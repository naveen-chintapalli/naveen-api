from fastapi import FastAPI, HTTPException, Depends, Header
from typing import Optional, Dict
from models import UserRegister, UserLogin, UserProfile
from auth import hash_password, verify_password, create_access_token, decode_access_token
from datetime import timedelta

app = FastAPI()


users_db: Dict[str, Dict] = {}

@app.post("/register")
def register(user: UserRegister):
    if user.username in users_db:
        raise HTTPException(status_code=400, detail="Username already exists")
    
    users_db[user.username] = {
        "username": user.username,
        "email": user.email,
        "password": hash_password(user.password)
    }
    return {"message": "User registered successfully"}

@app.post("/login")
def login(user: UserLogin):
    db_user = users_db.get(user.username)
    if not db_user or not verify_password(user.password, db_user["password"]):
        raise HTTPException(status_code=401, detail="Invalid username or password")

    token = create_access_token(
        data={"sub": user.username},
        expires_delta=timedelta(minutes=5)
    )
    return {"access_token": token, "token_type": "bearer"}

@app.get("/profile")
def get_profile(Authorization: Optional[str] = Header(None)):
    if not Authorization or not Authorization.startswith("Bearer "):
        raise HTTPException(status_code=401, detail="Missing or invalid token")

    token = Authorization.split(" ")[1]
    payload = decode_access_token(token)
    if not payload:
        raise HTTPException(status_code=401, detail="Invalid or expired token")

    username = payload.get("sub")
    user = users_db.get(username)
    if not user:
        raise HTTPException(status_code=404, detail="User not found")

    return UserProfile(username=user["username"], email=user["email"])

@app.post("/logout")
def logout():
    return {"message": "Logout successful (no session to clear)"}
