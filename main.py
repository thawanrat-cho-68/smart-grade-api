from fastapi import FastAPI
from schemas import StudentRecord
from services import GradeCalculator

app = FastAPI()

@app.get("/")
def health_check():
    return {"status": "online"}

@app.post("/calculate-grade")
def process(payload: StudentRecord):
    engine = GradeCalculator(payload)
    return engine.get_summary()