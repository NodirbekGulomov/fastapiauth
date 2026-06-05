from sqlalchemy import select

from app.core.security import hash_password
from app.db.base import SessionLocal
from app.db.models import User

users = [
    {"username": "admin", "password": hash_password("admin"), "role": "ADMIN"},
    {
        "username": "super_admin",
        "password": hash_password("super_admin"),
        "role": "SUPER_ADMIN",
    },
]


def init_admin_users():
    with SessionLocal() as db:
        for user in users:
            if not db.execute(
                select(User).where(User.username == user["username"])
            ).scalar_one_or_none():
                db_user = User(**user)
                db.add(db_user)

        db.commit()
