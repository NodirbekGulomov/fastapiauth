from sqlalchemy import select
from sqlalchemy.orm import Session

from app.db.models import User


def get_all_users(db: Session):
    return db.execute(select(User)).scalars()
