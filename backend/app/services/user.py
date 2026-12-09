from sqlalchemy.exc import SQLAlchemyError
from sqlalchemy.orm import Session

from app.core.errors import ConflictError
from app.core.security import hash_password
from app.db.models.user import User
from app.repositories.user import add, get_by_username
from app.schemas.user import UserCreate


def create_user(db: Session, data: UserCreate, role: str):
    existing = get_by_username(db, data.username)
    if existing is not None:
        raise ConflictError("Пользователь с таким логином уже существует")
    password_hash = hash_password(data.password)
    user = User(
        username=data.username,
        full_name=data.full_name,
        email=data.email,
        password_hash=password_hash,
        role=role,
    )
    try:
        add(db, user)
        db.commit()
    except SQLAlchemyError:
        db.rollback()
        raise
    db.refresh(user)
    return user
