from sqlalchemy.exc import IntegrityError
from sqlalchemy.orm import Session

from app.security import hash_password

from app.models.user import User
from app.schemas.user import UserCreate


class DuplicateEmailError(Exception):
    pass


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
        raise DuplicateEmailError from error
    return user
