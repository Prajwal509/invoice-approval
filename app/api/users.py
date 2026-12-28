from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session

from app.db import get_session
from app.schemas.user import UserCreate, UserRead, LoginRequest, TokenRead
from app.services.users import DuplicateUserError, create_user, authenticate_user
from app.security import create_access_token

router = APIRouter()

@router.post("/users", status_code=201, response_model=UserRead)
def post_user(data: UserCreate, session: Session = Depends(get_session)):
    try:
        return create_user(session, data)
    except DuplicateUserError:
        raise HTTPException(status_code=409, detail="This user already exists")


@router.post("/login", response_model=TokenRead)
def login(data: LoginRequest, session: Session = Depends(get_session)):
    user = authenticate_user(session, data.email, data.password)
    if user is None:
        raise HTTPException(status_code=401, detail="Wrong email or password")
    return {"access_token": create_access_token(user.id), "token_type": "bearer"}