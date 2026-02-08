"""
Test configuration and fixtures for backend tests.
"""
import pytest
from fastapi.testclient import TestClient
from sqlmodel import Session, SQLModel, create_engine
from sqlmodel.pool import StaticPool
from typing import Generator
from jose import jwt
from datetime import datetime, timedelta, timezone

from ..main import app
from ..deps import get_db
from ..auth import get_current_user
from ..config import settings
from ..models import User, Task


# Create in-memory SQLite database for testing
@pytest.fixture(name="session", scope="function")
def session_fixture() -> Generator[Session, None, None]:
    """
    Create a test database session using SQLite in-memory database.
    """
    engine = create_engine(
        "sqlite:///:memory:",
        connect_args={"check_same_thread": False},
        poolclass=StaticPool,
    )
    SQLModel.metadata.create_all(engine)

    with Session(engine) as session:
        yield session

    SQLModel.metadata.drop_all(engine)


@pytest.fixture(name="client")
def client_fixture(session: Session) -> Generator[TestClient, None, None]:
    """
    Create a test client with overridden dependencies.
    """
    def get_session_override():
        return session

    app.dependency_overrides[get_db] = get_session_override

    client = TestClient(app)
    yield client

    app.dependency_overrides.clear()


@pytest.fixture(name="test_user")
def test_user_fixture(session: Session) -> User:
    """
    Create a test user in the database.
    """
    user = User(
        id="test_user_123",
        email="test@example.com",
        name="Test User"
    )
    session.add(user)
    session.commit()
    session.refresh(user)
    return user


@pytest.fixture(name="test_user_2")
def test_user_2_fixture(session: Session) -> User:
    """
    Create a second test user for authorization tests.
    """
    user = User(
        id="test_user_456",
        email="test2@example.com",
        name="Test User 2"
    )
    session.add(user)
    session.commit()
    session.refresh(user)
    return user


@pytest.fixture(name="auth_token")
def auth_token_fixture(test_user: User) -> str:
    """
    Create a valid JWT token for the test user.
    """
    expires_delta = timedelta(minutes=30)
    expire = datetime.now(timezone.utc) + expires_delta

    to_encode = {
        "sub": test_user.id,
        "exp": expire
    }

    encoded_jwt = jwt.encode(
        to_encode,
        settings.SECRET_KEY,
        algorithm="HS256"
    )

    return encoded_jwt


@pytest.fixture(name="auth_token_user_2")
def auth_token_user_2_fixture(test_user_2: User) -> str:
    """
    Create a valid JWT token for the second test user.
    """
    expires_delta = timedelta(minutes=30)
    expire = datetime.now(timezone.utc) + expires_delta

    to_encode = {
        "sub": test_user_2.id,
        "exp": expire
    }

    encoded_jwt = jwt.encode(
        to_encode,
        settings.SECRET_KEY,
        algorithm="HS256"
    )

    return encoded_jwt


@pytest.fixture(name="auth_headers")
def auth_headers_fixture(auth_token: str) -> dict:
    """
    Create authorization headers with JWT token.
    """
    return {"Authorization": f"Bearer {auth_token}"}


@pytest.fixture(name="auth_headers_user_2")
def auth_headers_user_2_fixture(auth_token_user_2: str) -> dict:
    """
    Create authorization headers for second user.
    """
    return {"Authorization": f"Bearer {auth_token_user_2}"}


@pytest.fixture(name="test_task")
def test_task_fixture(session: Session, test_user: User) -> Task:
    """
    Create a test task in the database.
    """
    task = Task(
        title="Test Task",
        description="This is a test task",
        completed=False,
        user_id=test_user.id
    )
    session.add(task)
    session.commit()
    session.refresh(task)
    return task


@pytest.fixture(name="test_tasks")
def test_tasks_fixture(session: Session, test_user: User) -> list[Task]:
    """
    Create multiple test tasks in the database.
    """
    tasks = [
        Task(
            title="Task 1",
            description="First task",
            completed=False,
            user_id=test_user.id
        ),
        Task(
            title="Task 2",
            description="Second task",
            completed=True,
            user_id=test_user.id
        ),
        Task(
            title="Task 3",
            description="Third task",
            completed=False,
            user_id=test_user.id
        ),
    ]

    for task in tasks:
        session.add(task)

    session.commit()

    for task in tasks:
        session.refresh(task)

    return tasks
