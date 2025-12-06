from pydantic import BaseModel


class ApplicationCreate(BaseModel):
    user_id: str
    job_id: str


class ApplicationResponse(BaseModel):
    id: str
    user_id: str
    job_id: str
    created_at: str
