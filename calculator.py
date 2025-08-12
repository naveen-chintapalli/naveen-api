from fastapi import FastAPI, HTTPException
from pydantic import BaseModel

app = FastAPI()


class OperationInput(BaseModel):
    number1: float
    number2: float

# Add
@app.post("/add")
def add(input: OperationInput):
    result = input.number1 + input.number2
    return {"result": result}

# Sub
@app.post("/subtract")
def subtract(input: OperationInput):
    result = input.number1 - input.number2
    return {"result": result}

# Multi
@app.post("/multiply")
def multiply(input: OperationInput):
    result = input.number1 * input.number2
    return {"result": result}

# Div
@app.post("/divide")
def divide(input: OperationInput):
    if input.number2 == 0:
        raise HTTPException(status_code=400, detail="Division by zero is not allowed")
    result = input.number1 / input.number2
    return {"result": result}
