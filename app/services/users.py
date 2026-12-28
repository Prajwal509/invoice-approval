from sqlalchemy.exc import IntegrityError
from sqlalchemy.orm import Session
from sqlalchemy import select

from app.security import hash_password, verify_password

from app.models.user import User
from app.schemas.user import UserCreate


class DuplicateUserError(Exception):
    pass


DUMMY_HASH = hash_password("not a real password")


def create_user(session: Session, data: UserCreate) -> User:
    user = User(
        email=data.email,
        password_hash=hash_password(data.password)
    )
    session.add(user)
    try: 
        session.commit()
    except IntegrityError as error:
        session.rollback()
        raise DuplicateUserError from error
    return user


def authenticate_user(session: Session, email: str, password: str) -> User | None:
    user = session.scalar(select(User).where(User.email == email))
    if user is None:
        verify_password(password,DUMMY_HASH)
        return None
    if not verify_password(password,user.password_hash):
        return None
    return user