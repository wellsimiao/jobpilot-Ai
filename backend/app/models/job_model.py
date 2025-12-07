from typing import Optional
from pydantic import BaseModel

class JobModel(BaseModel):
    title: str
    company: str
    location: str
    description: str
    salary: Optional[float] = None
