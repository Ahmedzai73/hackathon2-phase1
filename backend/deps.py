from sqlmodel import Session
from .database import get_session


def get_db():
    """
    Dependency to get database session
    """
    yield from get_session()