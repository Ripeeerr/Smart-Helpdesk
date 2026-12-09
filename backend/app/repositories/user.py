from sqlalchemy import select
from sqlalchemy.orm import Session

from app.db.models import User


def get_by_username(db: Session, username):
    return db.scalar(select(User).where(User.username == username))


def add(db: Session, user: User):
    db.add(user)
