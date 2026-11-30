from fastapi import FastAPI
from pydantic import BaseModel

app = FastAPI(title="Student API")

class StudentOut(BaseModel):
    reg_no: str
    name: str
    cgpa: float

@app.get("/api/students", response_model=list[StudentOut])
def list_students():
    return [
        {"reg_no": "BSDS-2024-001", "name": "Ali Ahmed", "cgpa": 3.65}
    ]