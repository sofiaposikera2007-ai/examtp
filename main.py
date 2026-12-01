from fastapi import FastAPI, HTTPException
from app.vacation import vacation_days, InvalidDataError

app = FastAPI(title="Vacation calculator")

@app.get("/vacation")
def get_vacation(worked_days: int):
    try:
        return {"worked_days": worked_days, "vacation_days": vacation_days(worked_days)}
    except InvalidDataError as e:
        raise HTTPException(status_code=400, detail=str(e))