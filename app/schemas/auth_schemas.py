from datetime import datetime

from pydantic import BaseModel


class UserSignup(BaseModel):
    username: str
    password: str


class LoginSchema(BaseModel):
    username: str
    password: str


class LoginResponse(BaseModel):
    access_token: str


class UserResponse(BaseModel):
    id: int
    username: str
    role: str
    created_at: datetime


class CurrentUser(BaseModel):
    user_id: int
    username: str
    role: str
