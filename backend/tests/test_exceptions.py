"""
Tests for custom exception handling.
"""
import pytest
from fastapi.testclient import TestClient

from ..models import User


class TestExceptionHandling:
    """Tests for custom exception handlers."""

    def test_task_not_found_exception(
        self,
        client: TestClient,
        test_user: User,
        auth_headers: dict
    ):
        """Test TaskNotFoundException returns proper error response."""
        response = client.get(
            f"/api/{test_user.id}/99999",
            headers=auth_headers
        )

        assert response.status_code == 404
        data = response.json()
        assert "detail" in data
        assert "not found" in data["detail"].lower()

    def test_unauthorized_exception(
        self,
        client: TestClient,
        test_user: User,
        test_user_2: User,
        auth_headers_user_2: dict
    ):
        """Test UnauthorizedException returns proper error response."""
        response = client.get(
            f"/api/{test_user.id}/",
            headers=auth_headers_user_2
        )

        assert response.status_code == 401
        data = response.json()
        assert "detail" in data
        assert "not authorized" in data["detail"].lower()

    def test_validation_exception(
        self,
        client: TestClient,
        test_user: User,
        auth_headers: dict
    ):
        """Test ValidationException returns proper error response."""
        task_data = {
            "title": "",  # Empty title should trigger Pydantic validation error (422)
            "completed": False
        }

        response = client.post(
            f"/api/{test_user.id}/",
            json=task_data,
            headers=auth_headers
        )

        assert response.status_code == 422  # Pydantic validation returns 422
        data = response.json()
        assert "detail" in data

    def test_request_validation_error(
        self,
        client: TestClient,
        test_user: User,
        auth_headers: dict
    ):
        """Test that invalid request data returns validation error."""
        # Missing required field
        task_data = {
            "description": "Missing title field"
        }

        response = client.post(
            f"/api/{test_user.id}/",
            json=task_data,
            headers=auth_headers
        )

        assert response.status_code == 422
        data = response.json()
        assert "detail" in data
