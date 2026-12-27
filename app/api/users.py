from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session

from app.db import get_session
from app.schemas.user import UserCreate, UserRead
from app.services.users import DuplicateUserError, create_user

router = APIRouter()

@router.post("/users", status_code=201, response_model=UserRead)
def post_user(data: UserCreate, session: Session = Depends(get_session)):
    try:
        return create_user(session, data)
    except DuplicateUserError:
        raise HTTPException(status_code=409, detail="This user already exists")
