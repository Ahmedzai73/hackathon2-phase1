"""
Tests for task API endpoints.
"""
import pytest
from fastapi.testclient import TestClient
from sqlmodel import Session

from ..models import User, Task


class TestReadTasks:
    """Tests for GET /api/{user_id}/tasks endpoint."""

    def test_read_tasks_success(
        self,
        client: TestClient,
        test_user: User,
        test_tasks: list[Task],
        auth_headers: dict
    ):
        """Test successfully retrieving all tasks for a user."""
        response = client.get(
            f"/api/{test_user.id}/",
            headers=auth_headers
        )

        assert response.status_code == 200
        data = response.json()
        assert len(data) == 3
        assert data[0]["title"] == "Task 1"
        assert data[1]["title"] == "Task 2"
        assert data[2]["title"] == "Task 3"

    def test_read_tasks_filter_pending(
        self,
        client: TestClient,
        test_user: User,
        test_tasks: list[Task],
        auth_headers: dict
    ):
        """Test filtering tasks by pending status."""
        response = client.get(
            f"/api/{test_user.id}/?status_filter=pending",
            headers=auth_headers
        )

        assert response.status_code == 200
        data = response.json()
        assert len(data) == 2
        assert all(not task["completed"] for task in data)

    def test_read_tasks_filter_completed(
        self,
        client: TestClient,
        test_user: User,
        test_tasks: list[Task],
        auth_headers: dict
    ):
        """Test filtering tasks by completed status."""
        response = client.get(
            f"/api/{test_user.id}/?status_filter=completed",
            headers=auth_headers
        )

        assert response.status_code == 200
        data = response.json()
        assert len(data) == 1
        assert data[0]["completed"] is True

    def test_read_tasks_pagination(
        self,
        client: TestClient,
        test_user: User,
        test_tasks: list[Task],
        auth_headers: dict
    ):
        """Test pagination with skip and limit."""
        response = client.get(
            f"/api/{test_user.id}/?skip=1&limit=1",
            headers=auth_headers
        )

        assert response.status_code == 200
        data = response.json()
        assert len(data) == 1
        assert data[0]["title"] == "Task 2"

    def test_read_tasks_unauthorized_user(
        self,
        client: TestClient,
        test_user: User,
        test_user_2: User,
        test_tasks: list[Task],
        auth_headers_user_2: dict
    ):
        """Test that users cannot access other users' tasks."""
        response = client.get(
            f"/api/{test_user.id}/",
            headers=auth_headers_user_2
        )

        assert response.status_code == 401
        assert "Not authorized" in response.json()["detail"]

    def test_read_tasks_no_auth(
        self,
        client: TestClient,
        test_user: User,
        test_tasks: list[Task]
    ):
        """Test that authentication is required."""
        response = client.get(f"/api/{test_user.id}/")

        assert response.status_code == 401


class TestReadTask:
    """Tests for GET /api/{user_id}/tasks/{task_id} endpoint."""

    def test_read_task_success(
        self,
        client: TestClient,
        test_user: User,
        test_task: Task,
        auth_headers: dict
    ):
        """Test successfully retrieving a specific task."""
        response = client.get(
            f"/api/{test_user.id}/{test_task.id}",
            headers=auth_headers
        )

        assert response.status_code == 200
        data = response.json()
        assert data["id"] == test_task.id
        assert data["title"] == test_task.title
        assert data["description"] == test_task.description

    def test_read_task_not_found(
        self,
        client: TestClient,
        test_user: User,
        auth_headers: dict
    ):
        """Test retrieving a non-existent task."""
        response = client.get(
            f"/api/{test_user.id}/99999",
            headers=auth_headers
        )

        assert response.status_code == 404
        assert "not found" in response.json()["detail"].lower()

    def test_read_task_unauthorized_user(
        self,
        client: TestClient,
        test_user: User,
        test_task: Task,
        auth_headers_user_2: dict
    ):
        """Test that users cannot access other users' tasks."""
        response = client.get(
            f"/api/{test_user.id}/{test_task.id}",
            headers=auth_headers_user_2
        )

        assert response.status_code == 401


class TestCreateTask:
    """Tests for POST /api/{user_id}/tasks endpoint."""

    def test_create_task_success(
        self,
        client: TestClient,
        test_user: User,
        auth_headers: dict
    ):
        """Test successfully creating a new task."""
        task_data = {
            "title": "New Task",
            "description": "A new test task",
            "completed": False
        }

        response = client.post(
            f"/api/{test_user.id}/",
            json=task_data,
            headers=auth_headers
        )

        assert response.status_code == 200
        data = response.json()
        assert data["title"] == task_data["title"]
        assert data["description"] == task_data["description"]
        assert data["completed"] is False
        assert data["user_id"] == test_user.id
        assert "id" in data

    def test_create_task_minimal(
        self,
        client: TestClient,
        test_user: User,
        auth_headers: dict
    ):
        """Test creating a task with only required fields."""
        task_data = {
            "title": "Minimal Task",
            "completed": False
        }

        response = client.post(
            f"/api/{test_user.id}/",
            json=task_data,
            headers=auth_headers
        )

        assert response.status_code == 200
        data = response.json()
        assert data["title"] == task_data["title"]
        assert data["description"] is None

    def test_create_task_title_too_short(
        self,
        client: TestClient,
        test_user: User,
        auth_headers: dict
    ):
        """Test validation for title that's too short."""
        task_data = {
            "title": "",
            "completed": False
        }

        response = client.post(
            f"/api/{test_user.id}/",
            json=task_data,
            headers=auth_headers
        )

        assert response.status_code == 422  # Pydantic validation returns 422

    def test_create_task_title_too_long(
        self,
        client: TestClient,
        test_user: User,
        auth_headers: dict
    ):
        """Test validation for title that's too long."""
        task_data = {
            "title": "x" * 201,
            "completed": False
        }

        response = client.post(
            f"/api/{test_user.id}/",
            json=task_data,
            headers=auth_headers
        )

        assert response.status_code == 422  # Pydantic validation returns 422

    def test_create_task_description_too_long(
        self,
        client: TestClient,
        test_user: User,
        auth_headers: dict
    ):
        """Test validation for description that's too long."""
        task_data = {
            "title": "Valid Title",
            "description": "x" * 1001,
            "completed": False
        }

        response = client.post(
            f"/api/{test_user.id}/",
            json=task_data,
            headers=auth_headers
        )

        assert response.status_code == 422  # Pydantic validation returns 422

    def test_create_task_unauthorized_user(
        self,
        client: TestClient,
        test_user: User,
        auth_headers_user_2: dict
    ):
        """Test that users cannot create tasks for other users."""
        task_data = {
            "title": "Unauthorized Task",
            "completed": False
        }

        response = client.post(
            f"/api/{test_user.id}/",
            json=task_data,
            headers=auth_headers_user_2
        )

        assert response.status_code == 401


class TestUpdateTask:
    """Tests for PUT /api/{user_id}/tasks/{task_id} endpoint."""

    def test_update_task_success(
        self,
        client: TestClient,
        test_user: User,
        test_task: Task,
        auth_headers: dict
    ):
        """Test successfully updating a task."""
        update_data = {
            "title": "Updated Title",
            "description": "Updated description",
            "completed": True
        }

        response = client.put(
            f"/api/{test_user.id}/{test_task.id}",
            json=update_data,
            headers=auth_headers
        )

        assert response.status_code == 200
        data = response.json()
        assert data["title"] == update_data["title"]
        assert data["description"] == update_data["description"]
        assert data["completed"] is True

    def test_update_task_partial(
        self,
        client: TestClient,
        test_user: User,
        test_task: Task,
        auth_headers: dict
    ):
        """Test partially updating a task."""
        update_data = {
            "title": "Only Title Updated"
        }

        response = client.put(
            f"/api/{test_user.id}/{test_task.id}",
            json=update_data,
            headers=auth_headers
        )

        assert response.status_code == 200
        data = response.json()
        assert data["title"] == update_data["title"]
        assert data["description"] == test_task.description

    def test_update_task_not_found(
        self,
        client: TestClient,
        test_user: User,
        auth_headers: dict
    ):
        """Test updating a non-existent task."""
        update_data = {
            "title": "Updated Title"
        }

        response = client.put(
            f"/api/{test_user.id}/99999",
            json=update_data,
            headers=auth_headers
        )

        assert response.status_code == 404

    def test_update_task_unauthorized_user(
        self,
        client: TestClient,
        test_user: User,
        test_task: Task,
        auth_headers_user_2: dict
    ):
        """Test that users cannot update other users' tasks."""
        update_data = {
            "title": "Unauthorized Update"
        }

        response = client.put(
            f"/api/{test_user.id}/{test_task.id}",
            json=update_data,
            headers=auth_headers_user_2
        )

        assert response.status_code == 401


class TestDeleteTask:
    """Tests for DELETE /api/{user_id}/tasks/{task_id} endpoint."""

    def test_delete_task_success(
        self,
        client: TestClient,
        test_user: User,
        test_task: Task,
        auth_headers: dict
    ):
        """Test successfully deleting a task."""
        response = client.delete(
            f"/api/{test_user.id}/{test_task.id}",
            headers=auth_headers
        )

        assert response.status_code == 200
        assert "deleted successfully" in response.json()["message"]

        # Verify task is actually deleted
        get_response = client.get(
            f"/api/{test_user.id}/{test_task.id}",
            headers=auth_headers
        )
        assert get_response.status_code == 404

    def test_delete_task_not_found(
        self,
        client: TestClient,
        test_user: User,
        auth_headers: dict
    ):
        """Test deleting a non-existent task."""
        response = client.delete(
            f"/api/{test_user.id}/99999",
            headers=auth_headers
        )

        assert response.status_code == 404

    def test_delete_task_unauthorized_user(
        self,
        client: TestClient,
        test_user: User,
        test_task: Task,
        auth_headers_user_2: dict
    ):
        """Test that users cannot delete other users' tasks."""
        response = client.delete(
            f"/api/{test_user.id}/{test_task.id}",
            headers=auth_headers_user_2
        )

        assert response.status_code == 401


class TestToggleTaskCompletion:
    """Tests for PATCH /api/{user_id}/tasks/{task_id}/complete endpoint."""

    def test_toggle_completion_to_true(
        self,
        client: TestClient,
        test_user: User,
        test_task: Task,
        auth_headers: dict
    ):
        """Test toggling task completion from false to true."""
        assert test_task.completed is False

        response = client.patch(
            f"/api/{test_user.id}/{test_task.id}/complete",
            headers=auth_headers
        )

        assert response.status_code == 200
        data = response.json()
        assert data["completed"] is True
        assert data["id"] == test_task.id

    def test_toggle_completion_to_false(
        self,
        client: TestClient,
        session: Session,
        test_user: User,
        auth_headers: dict
    ):
        """Test toggling task completion from true to false."""
        # Create a completed task
        task = Task(
            title="Completed Task",
            description="Already completed",
            completed=True,
            user_id=test_user.id
        )
        session.add(task)
        session.commit()
        session.refresh(task)

        response = client.patch(
            f"/api/{test_user.id}/{task.id}/complete",
            headers=auth_headers
        )

        assert response.status_code == 200
        data = response.json()
        assert data["completed"] is False

    def test_toggle_completion_not_found(
        self,
        client: TestClient,
        test_user: User,
        auth_headers: dict
    ):
        """Test toggling completion for non-existent task."""
        response = client.patch(
            f"/api/{test_user.id}/99999/complete",
            headers=auth_headers
        )

        assert response.status_code == 404

    def test_toggle_completion_unauthorized_user(
        self,
        client: TestClient,
        test_user: User,
        test_task: Task,
        auth_headers_user_2: dict
    ):
        """Test that users cannot toggle other users' tasks."""
        response = client.patch(
            f"/api/{test_user.id}/{test_task.id}/complete",
            headers=auth_headers_user_2
        )

        assert response.status_code == 401
