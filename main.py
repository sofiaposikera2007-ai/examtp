from fastapi import FastAPI, HTTPException
from vacation import vacation_days, InvalidDataError

app = FastAPI(title="Vacation calculator")

@app.get("/")
def home():
    return {"message": "Vacation calculator is running"}

@app.get("/vacation")
def get_vacation(worked_days: int):
    try:
        return {"worked_days": worked_days, "vacation_days": vacation_days(worked_days)}
    except InvalidDataError as e:
        raise HTTPException(status_code=400, detail=str(e))