"""
Tests for authentication functionality.
"""
import pytest
from fastapi.testclient import TestClient
from jose import jwt
from datetime import datetime, timedelta

from ..config import settings
from ..models import User


class TestAuthentication:
    """Tests for JWT authentication."""

    def test_valid_token(
        self,
        client: TestClient,
        test_user: User,
        auth_token: str,
        auth_headers: dict
    ):
        """Test that a valid JWT token allows access."""
        response = client.get(
            f"/api/{test_user.id}/",
            headers=auth_headers
        )

        assert response.status_code == 200

    def test_missing_token(
        self,
        client: TestClient,
        test_user: User
    ):
        """Test that missing token returns 401."""
        response = client.get(f"/api/{test_user.id}/")

        assert response.status_code == 401

    def test_invalid_token_format(
        self,
        client: TestClient,
        test_user: User
    ):
        """Test that invalid token format returns 401."""
        headers = {"Authorization": "Bearer invalid_token_format"}
        response = client.get(
            f"/api/{test_user.id}/",
            headers=headers
        )

        assert response.status_code == 401

    def test_expired_token(
        self,
        client: TestClient,
        test_user: User
    ):
        """Test that expired token returns 401."""
        # Create an expired token
        expire = datetime.utcnow() - timedelta(minutes=30)
        to_encode = {
            "sub": test_user.id,
            "exp": expire
        }
        expired_token = jwt.encode(
            to_encode,
            settings.SECRET_KEY,
            algorithm="HS256"
        )

        headers = {"Authorization": f"Bearer {expired_token}"}
        response = client.get(
            f"/api/{test_user.id}/",
            headers=headers
        )

        assert response.status_code == 401

    def test_token_with_invalid_user_id(
        self,
        client: TestClient
    ):
        """Test that token with non-existent user ID still works for authorization check."""
        # Create token for non-existent user
        expire = datetime.utcnow() + timedelta(minutes=30)
        to_encode = {
            "sub": "non_existent_user",
            "exp": expire
        }
        token = jwt.encode(
            to_encode,
            settings.SECRET_KEY,
            algorithm="HS256"
        )

        headers = {"Authorization": f"Bearer {token}"}
        response = client.get(
            "/api/non_existent_user/",
            headers=headers
        )

        # Should return 200 with empty list (no tasks for this user)
        assert response.status_code == 200
        assert response.json() == []

    def test_token_without_bearer_prefix(
        self,
        client: TestClient,
        test_user: User,
        auth_token: str
    ):
        """Test that token without 'Bearer' prefix returns 401."""
        headers = {"Authorization": auth_token}
        response = client.get(
            f"/api/{test_user.id}/",
            headers=headers
        )

        assert response.status_code == 401

    def test_user_isolation(
        self,
        client: TestClient,
        test_user: User,
        test_user_2: User,
        test_task,
        auth_headers_user_2: dict
    ):
        """Test that users cannot access each other's resources."""
        # User 2 tries to access User 1's tasks
        response = client.get(
            f"/api/{test_user.id}/",
            headers=auth_headers_user_2
        )

        assert response.status_code == 401
        assert "Not authorized" in response.json()["detail"]
