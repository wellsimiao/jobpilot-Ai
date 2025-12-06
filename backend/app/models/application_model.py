from pydantic import BaseModel, Field
from typing import Optional
from datetime import datetime
from bson import ObjectId


class ApplicationModel(BaseModel):
    id: Optional[str] = Field(default=None, alias="_id")
    user_id: str
    job_id: str
    created_at: datetime = Field(default_factory=datetime.utcnow)

    class Config:
        populate_by_name = True
        json_encoders = {ObjectId: str}
