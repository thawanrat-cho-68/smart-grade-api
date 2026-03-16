from pydantic import BaseModel, Field
from typing import List

class SubjectInfo(BaseModel):
    title: str
    raw_score:float = Field(ge=0, le=100)

class StudentRecord(BaseModel):
    sid: int
    name: str
    results: List[SubjectInfo]