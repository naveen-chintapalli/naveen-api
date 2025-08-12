from fastapi import FastAPI
app = FastAPI()
@app.get("/first")
def hellow_world():
    return {"message": "Hello fastapi"}

