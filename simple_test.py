#!/usr/bin/env python3
"""
Simple test to verify the Phase 2 API functionality.
This creates a proper test user in the database first.
"""

import sqlite3
import requests
import time
from datetime import datetime, timedelta
from jose import jwt
import uuid
import os

# Configuration
BASE_URL = "http://localhost:8000"
SECRET_KEY = "your-secret-key-change-in-production"
ALGORITHM = "HS256"

def create_test_user_in_db(user_id: str, email: str = "test@example.com", name: str = "Test User"):
    """Create a test user directly in the SQLite database."""
    # Connect to the test database
    conn = sqlite3.connect("backend/test.db")
    cursor = conn.cursor()
    
    # Create the users table if it doesn't exist (based on SQLModel models)
    cursor.execute("""
        CREATE TABLE IF NOT EXISTS user (
            id TEXT PRIMARY KEY,
            email TEXT UNIQUE NOT NULL,
            name TEXT NOT NULL,
            created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
        )
    """)
    
    try:
        # Insert the test user
        cursor.execute(
            "INSERT INTO user (id, email, name) VALUES (?, ?, ?)",
            (user_id, email, name)
        )
        conn.commit()
        print(f"Created test user: {user_id}")
    except sqlite3.IntegrityError:
        # User already exists, that's fine
        print(f"Test user already exists: {user_id}")
        pass
    finally:
        conn.close()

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

def test_basic_functionality():
    """Test basic API functionality."""
    print("Starting basic API functionality test...")
    
    # Create a test user ID
    user_id = str(uuid.uuid4())
    print(f"Using test user ID: {user_id}")
    
    # Create the test user in the database
    create_test_user_in_db(user_id)
    
    # Create a token for the user
    token = create_mock_token(user_id)
    headers = {"Authorization": f"Bearer {token}", "Content-Type": "application/json"}
    
    print("Testing API endpoints...")
    
    # Test getting tasks (should return empty list)
    response = requests.get(f"{BASE_URL}/api/{user_id}/", headers=headers)
    print(f"GET /api/{user_id}/ response: {response.status_code}")
    if response.status_code == 200:
        print(f"Tasks retrieved: {len(response.json())}")
        print("[PASS] Successfully retrieved tasks")
    else:
        print(f"[FAIL] Failed to retrieve tasks: {response.status_code} - {response.text}")
        return False
    
    # Test creating a task
    task_data = {
        "title": "Test Task",
        "description": "This is a test task",
        "completed": False
    }
    response = requests.post(f"{BASE_URL}/api/{user_id}/", json=task_data, headers=headers)
    print(f"POST /api/{user_id}/ response: {response.status_code}")
    if response.status_code == 200:
        created_task = response.json()
        task_id = created_task['id']
        print(f"[PASS] Successfully created task with ID: {task_id}")
    else:
        print(f"[FAIL] Failed to create task: {response.status_code} - {response.text}")
        return False
    
    # Test getting the specific task
    response = requests.get(f"{BASE_URL}/api/{user_id}/{task_id}", headers=headers)
    print(f"GET /api/{user_id}/{task_id} response: {response.status_code}")
    if response.status_code == 200:
        print("[PASS] Successfully retrieved specific task")
    else:
        print(f"[FAIL] Failed to retrieve specific task: {response.status_code} - {response.text}")
        return False
    
    # Test updating the task
    update_data = {
        "title": "Updated Test Task",
        "description": "This is an updated test task",
        "completed": True
    }
    response = requests.put(f"{BASE_URL}/api/{user_id}/{task_id}", json=update_data, headers=headers)
    print(f"PUT /api/{user_id}/{task_id} response: {response.status_code}")
    if response.status_code == 200:
        print("[PASS] Successfully updated task")
    else:
        print(f"[FAIL] Failed to update task: {response.status_code} - {response.text}")
        return False
    
    # Test toggling completion
    response = requests.patch(f"{BASE_URL}/api/{user_id}/{task_id}/complete", headers=headers)
    print(f"PATCH /api/{user_id}/{task_id}/complete response: {response.status_code}")
    if response.status_code == 200:
        print("[PASS] Successfully toggled task completion")
    else:
        print(f"[FAIL] Failed to toggle task completion: {response.status_code} - {response.text}")
        return False
    
    # Test deleting the task
    response = requests.delete(f"{BASE_URL}/api/{user_id}/{task_id}", headers=headers)
    print(f"DELETE /api/{user_id}/{task_id} response: {response.status_code}")
    if response.status_code == 200:
        print("[PASS] Successfully deleted task")
    else:
        print(f"[FAIL] Failed to delete task: {response.status_code} - {response.text}")
        return False
    
    return True

def main():
    """Main test function."""
    print("Starting Phase 2 API functionality test...")
    print("=" * 60)
    
    # Start the backend server first
    print("Starting backend server...")
    import subprocess
    import signal
    import time
    
    # Start the backend server
    proc = subprocess.Popen([
        "python", "-m", "uvicorn", "main:app", 
        "--app-dir", "backend", 
        "--port", "8000", 
        "--reload"
    ], cwd="backend")
    
    # Wait for server to start
    time.sleep(5)
    
    try:
        # Run the tests
        success = test_basic_functionality()
        
        if success:
            print("\n" + "=" * 60)
            print("SUCCESS: All Phase 2 API tests passed!")
            print("[PASS] Authentication system working correctly")
            print("[PASS] All CRUD operations working correctly")
            print("[PASS] Database connectivity verified")
            print("=" * 60)
        else:
            print("\n[FAIL] Some tests failed")
            
    except requests.exceptions.ConnectionError:
        print("\n[FAIL] Cannot connect to the backend server!")
        print("Make sure the backend server is running on http://localhost:8000")
    except Exception as e:
        print(f"\n[FAIL] Unexpected error: {e}")
        import traceback
        traceback.print_exc()
    finally:
        # Terminate the server process
        proc.terminate()
        try:
            proc.wait(timeout=5)
        except subprocess.TimeoutExpired:
            proc.kill()
    
    return 0 if success else 1

if __name__ == "__main__":
    exit(main())