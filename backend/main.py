import backend.depend as dp
from fastapi import FastAPI, HTTPException

app = FastAPI()

@app.get("/")
def home():
    return {"message": "Calculator API"}

def calculate(i: int, j: int, k: str):
    if k == '+':
        return dp.add(i, j)
    elif k == '-':
        return dp.subtract(i, j)
    elif k == '*':
        return dp.multiply(i, j)
    elif k == '/':
        return dp.divide(i, j)
    else:
        raise ValueError("Invalid operator")

@app.get("/cal")
def calculator_api(i: int, j: int, k: str):
    try:
        return {"result": calculate(i, j, k)}
    except (ValueError, ZeroDivisionError) as e:
        raise HTTPException(status_code=400, detail=str(e))