from fastapi import APIRouter, Depends, Header

from app.core.security import verify_access_token
from app.dependencies.auth_dependency import get_current_user
from app.dependencies.db_dependency import get_db
from app.schemas.auth_schemas import (
    CurrentUser,
    LoginResponse,
    LoginSchema,
    UserSignup,
    UserResponse,
)
from app.services import auth_service

router = APIRouter()


@router.post("/signup", response_model=UserResponse)
def sign_up(data: UserSignup, db=Depends(get_db)):
    return auth_service.create_user(data, db)


@router.post("/login", response_model=LoginResponse)
def login(data: LoginSchema, db=Depends(get_db)):
    return auth_service.handle_login(data, db)


@router.get("/profile")
def profile(current_user: CurrentUser = Depends(get_current_user)):
    return {"message": f"Hi, {current_user.username}"}
