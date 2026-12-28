from typing import Annotated

from datetime import datetime

from pydantic import BaseModel, ConfigDict, Field, StringConstraints

Email = Annotated[
    str,
    StringConstraints(
        strip_whitespace=True,
        to_lower=True,
        pattern=r"^[^@\s]+@[^@\s]+\.[^@\s]+$",
    ),
]


class UserCreate(BaseModel):
    email: Email
    password: str = Field(min_length=8, max_length=128)


class UserRead(BaseModel):
    model_config = ConfigDict(from_attributes=True)

    id: int
    email: Email
    created_at: datetime


class LoginRequest(BaseModel):
    email: Email
    password: str = Field(max_length=128)


class TokenRead(BaseModel):
    access_token: str
    token_type: str