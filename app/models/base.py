from sqlalchemy.orm import DeclarativeBase


class Base(DeclarativeBase):
    """Parent of every table class. It keeps a list of all our tables."""
