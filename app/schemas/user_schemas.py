from datetime import datetime

from pydantic import BaseModel


class UserResponse(BaseModel):
    id: int
    user: str
    role: str
    created_at: datetime
