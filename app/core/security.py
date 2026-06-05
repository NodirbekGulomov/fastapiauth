from datetime import datetime, timedelta, timezone

from jose import JWTError, jwt
from passlib.hash import pbkdf2_sha256

from app.core.config import ALGORITHM, SECRET_KEY


def hash_password(plain_password):
    return pbkdf2_sha256.hash(plain_password)


def verify_password(plain_password, hashed_password):
    return pbkdf2_sha256.verify(plain_password, hashed_password)


def create_access_token(data: dict):
    expire = datetime.now(timezone.utc) + timedelta(minutes=30)

    to_encode = data.copy()
    to_encode["exp"] = expire

    return jwt.encode(to_encode, SECRET_KEY, ALGORITHM)


def verify_access_token(token):
    try:
        return jwt.decode(token, SECRET_KEY, ALGORITHM)
    except JWTError:
        return None
