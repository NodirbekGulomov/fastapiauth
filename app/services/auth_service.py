from fastapi import HTTPException
from sqlalchemy import select
from sqlalchemy.orm import Session

from app.core.security import create_access_token, hash_password, verify_password
from app.db.models import User
from app.schemas.auth_schemas import LoginResponse, LoginSchema, UserSignup


def create_user(data: UserSignup, db: Session):
    user = db.execute(
        select(User).where(User.username == data.username)
    ).scalar_one_or_none()

    if user:
        raise HTTPException(status_code=409, detail="Username already exist")

    user = User(**data.model_dump())
    user.role = "USER"
    user.password = hash_password(data.password)

    db.add(user)
    db.commit()

    return user


def handle_login(data: LoginSchema, db: Session):
    user = db.execute(
        select(User).where(User.username == data.username)
    ).scalar_one_or_none()

    if not user:
        raise HTTPException(status_code=401, detail="Username or password is incorrect")

    if not verify_password(data.password, user.password):
        raise HTTPException(status_code=401, detail="Username or password is incorrect")

    access_token = create_access_token(
        {"user_id": user.id, "username": user.username, "role": user.role}
    )

    return LoginResponse(access_token=access_token)
