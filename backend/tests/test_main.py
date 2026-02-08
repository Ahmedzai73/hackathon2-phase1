"""
Tests for main application endpoints.
"""
import pytest
from fastapi.testclient import TestClient


class TestMainEndpoints:
    """Tests for main application endpoints."""

    def test_root_endpoint(self, client: TestClient):
        """Test the root endpoint returns welcome message."""
        response = client.get("/")

        assert response.status_code == 200
        data = response.json()
        assert "message" in data
        assert "Todo API" in data["message"]

    def test_health_check(self, client: TestClient):
        """Test the health check endpoint."""
        response = client.get("/health")

        assert response.status_code == 200
        data = response.json()
        assert data["status"] == "healthy"

    def test_invalid_endpoint(self, client: TestClient):
        """Test that invalid endpoints return 404."""
        response = client.get("/invalid/endpoint")

        assert response.status_code == 404
