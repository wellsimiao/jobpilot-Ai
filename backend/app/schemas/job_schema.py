from typing import Optional
from pydantic import BaseModel

class JobCreateSchema(BaseModel):
    title: str
    company: str
    location: str
    description: str
    salary: Optional[float] = None


class JobUpdateSchema(BaseModel):
    title: Optional[str] = None
    company: Optional[str] = None
    location: Optional[str] = None
    description: Optional[str] = None
    salary: Optional[float] = None


class JobResponseSchema(BaseModel):
    id: str
    title: str
    company: str
    location: str
    description: str
    salary: Optional[float]

