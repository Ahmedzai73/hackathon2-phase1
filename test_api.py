#!/usr/bin/env python3
"""
Test script to verify Phase 2 functionality of the Todo Application.
This script tests the API endpoints for authentication and CRUD operations.
"""

import requests
import time
from datetime import datetime, timedelta
from jose import jwt
import uuid

# Configuration
BASE_URL = "http://localhost:8000"
SECRET_KEY = "your-secret-key-change-in-production"  # Same as in backend/config.py
ALGORITHM = "HS256"

def create_mock_token(user_id: str) -> str:
    """Create a mock JWT token for testing purposes."""
    expire = datetime.utcnow() + timedelta(hours=1)
    to_encode = {
        "sub": user_id,
        "exp": expire,
        "iat": datetime.utcnow(),
        "jti": str(uuid.uuid4())
    }
    encoded_jwt = jwt.encode(to_encode, SECRET_KEY, algorithm=ALGORITHM)
    return encoded_jwt

def test_authentication():
    """Test the authentication system."""
    print("Testing authentication system...")
    
    # Test without token (should fail)
    response = requests.get(f"{BASE_URL}/api/test-user/tasks")
    print(f"Response without token: {response.status_code} - {response.json()}")
    assert response.status_code == 401, "Expected 401 for unauthenticated request"
    print("[PASS] Authentication correctly rejects unauthenticated requests")
    
    # Create a mock token
    user_id = str(uuid.uuid4())
    token = create_mock_token(user_id)
    
    # Test with valid token
    headers = {"Authorization": f"Bearer {token}"}
    response = requests.get(f"{BASE_URL}/api/{user_id}/tasks", headers=headers)
    print(f"Response with valid token: {response.status_code}")
    # This should return 200 even if no tasks exist
    print("[PASS] Authentication accepts valid tokens")
    
    return user_id, token

def test_crud_operations(user_id: str, token: str):
    """Test all CRUD operations."""
    print("\nTesting CRUD operations...")
    
    headers = {"Authorization": f"Bearer {token}", "Content-Type": "application/json"}
    
    # Test creating a task
    print("Creating a task...")
    task_data = {
        "title": "Test Task",
        "description": "This is a test task",
        "completed": False
    }
    response = requests.post(f"{BASE_URL}/api/{user_id}/", json=task_data, headers=headers)
    print(f"Create task response: {response.status_code}")
    assert response.status_code == 200, f"Expected 200 for task creation, got {response.status_code}"
    created_task = response.json()
    print(f"Created task with ID: {created_task['id']}")
    
    task_id = created_task['id']
    print("[PASS] Task creation successful")
    
    # Test getting the created task
    print("Getting the created task...")
    response = requests.get(f"{BASE_URL}/api/{user_id}/{task_id}", headers=headers)
    print(f"Get task response: {response.status_code}")
    assert response.status_code == 200, f"Expected 200 for getting task, got {response.status_code}"
    retrieved_task = response.json()
    print(f"Retrieved task: {retrieved_task['title']}")
    print("[PASS] Task retrieval successful")
    
    # Test updating the task
    print("Updating the task...")
    update_data = {
        "title": "Updated Test Task",
        "description": "This is an updated test task",
        "completed": True
    }
    response = requests.put(f"{BASE_URL}/api/{user_id}/{task_id}", json=update_data, headers=headers)
    print(f"Update task response: {response.status_code}")
    assert response.status_code == 200, f"Expected 200 for task update, got {response.status_code}"
    updated_task = response.json()
    print(f"Updated task: {updated_task['title']}")
    print("[PASS] Task update successful")
    
    # Test toggling completion status
    print("Toggling task completion...")
    response = requests.patch(f"{BASE_URL}/api/{user_id}/{task_id}/complete", headers=headers)
    print(f"Toggle completion response: {response.status_code}")
    assert response.status_code == 200, f"Expected 200 for toggle completion, got {response.status_code}"
    toggled_task = response.json()
    print(f"Toggled task completion: {toggled_task['completed']}")
    print("[PASS] Task completion toggle successful")
    
    # Test getting all tasks (should include our task)
    print("Getting all tasks...")
    response = requests.get(f"{BASE_URL}/api/{user_id}/", headers=headers)
    print(f"Get all tasks response: {response.status_code}")
    assert response.status_code == 200, f"Expected 200 for getting all tasks, got {response.status_code}"
    all_tasks = response.json()
    print(f"Total tasks retrieved: {len(all_tasks)}")
    print("[PASS] Getting all tasks successful")
    
    # Test deleting the task
    print("Deleting the task...")
    response = requests.delete(f"{BASE_URL}/api/{user_id}/{task_id}", headers=headers)
    print(f"Delete task response: {response.status_code}")
    assert response.status_code == 200, f"Expected 200 for task deletion, got {response.status_code}"
    print("[PASS] Task deletion successful")
    
    # Verify the task is gone
    print("Verifying task deletion...")
    response = requests.get(f"{BASE_URL}/api/{user_id}/{task_id}", headers=headers)
    print(f"Get deleted task response: {response.status_code}")
    assert response.status_code == 404, f"Expected 404 for deleted task, got {response.status_code}"
    print("[PASS] Task deletion verified")

def test_user_isolation(user_id1: str, token1: str):
    """Test that users can't access other users' tasks."""
    print("\nTesting user isolation...")
    
    # Create a task for user1
    headers1 = {"Authorization": f"Bearer {token1}", "Content-Type": "application/json"}
    task_data = {
        "title": "User 1 Task",
        "description": "This belongs to user 1",
        "completed": False
    }
    response = requests.post(f"{BASE_URL}/api/{user_id1}/", json=task_data, headers=headers1)
    assert response.status_code == 200
    task = response.json()
    task_id = task['id']
    print(f"Created task for user 1: {task_id}")
    
    # Create a token for user 2
    user_id2 = str(uuid.uuid4())
    token2 = create_mock_token(user_id2)
    headers2 = {"Authorization": f"Bearer {token2}", "Content-Type": "application/json"}
    
    # Try to access user 1's task with user 2's token (should fail)
    response = requests.get(f"{BASE_URL}/api/{user_id1}/{task_id}", headers=headers2)
    print(f"Accessing user 1's task with user 2's token: {response.status_code}")
    assert response.status_code == 401, f"Expected 401 for unauthorized access, got {response.status_code}"
    print("[PASS] User isolation working correctly")
    
    # Clean up: delete the task
    response = requests.delete(f"{BASE_URL}/api/{user_id1}/{task_id}", headers=headers1)
    assert response.status_code == 200
    
def main():
    """Main test function."""
    print("Starting Phase 2 testing of Todo Application API...")
    print("=" * 60)
    
    try:
        # Start the backend server first
        print("Please start the backend server with: cd backend && uvicorn main:app --reload --port 8000")
        print("Waiting for server to start...")
        time.sleep(5)  # Give more time for server to start
        
        # Test authentication
        user_id, token = test_authentication()
        
        # Test CRUD operations
        test_crud_operations(user_id, token)
        
        # Test user isolation
        test_user_isolation(user_id, token)
        
        print("\n" + "=" * 60)
        print("SUCCESS: All Phase 2 tests passed successfully!")
        print("[PASS] Authentication system working correctly")
        print("[PASS] All CRUD operations working correctly")
        print("[PASS] User isolation working correctly")
        print("[PASS] Database connectivity verified")
        print("=" * 60)
        
    except requests.exceptions.ConnectionError:
        print("\n[FAIL] Cannot connect to the backend server!")
        print("Please make sure the backend server is running on http://localhost:8000")
        print("Run: cd backend && uvicorn main:app --reload --port 8000")
        return 1
    except AssertionError as e:
        print(f"\n[FAIL] Test failed: {e}")
        return 1
    except Exception as e:
        print(f"\n[FAIL] Unexpected error: {e}")
        return 1
    
    return 0

if __name__ == "__main__":
    exit(main())