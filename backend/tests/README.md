# Backend Testing Guide

## Overview
This directory contains comprehensive tests for the Todo API backend.

## Test Structure

```
tests/
├── __init__.py
├── conftest.py          # Shared fixtures and test configuration
├── test_tasks.py        # Task API endpoint tests
├── test_auth.py         # Authentication tests
├── test_main.py         # Main application endpoint tests
└── test_exceptions.py   # Exception handling tests
```

## Running Tests

### Install Dependencies
```bash
pip install -r requirements.txt
```

### Run All Tests
```bash
pytest
```

### Run Specific Test File
```bash
pytest tests/test_tasks.py
```

### Run Specific Test Class
```bash
pytest tests/test_tasks.py::TestCreateTask
```

### Run Specific Test
```bash
pytest tests/test_tasks.py::TestCreateTask::test_create_task_success
```

### Run with Coverage Report
```bash
pytest --cov=. --cov-report=html
```

### Run Tests in Verbose Mode
```bash
pytest -v
```

### Run Tests with Output
```bash
pytest -s
```

## Test Coverage

The test suite covers:

### Task API Endpoints (test_tasks.py)
- ✅ GET /api/{user_id}/ - List all tasks
- ✅ GET /api/{user_id}/ with filters (pending, completed)
- ✅ GET /api/{user_id}/ with pagination
- ✅ GET /api/{user_id}/{task_id} - Get specific task
- ✅ POST /api/{user_id}/ - Create task
- ✅ PUT /api/{user_id}/{task_id} - Update task
- ✅ DELETE /api/{user_id}/{task_id} - Delete task
- ✅ PATCH /api/{user_id}/{task_id}/complete - Toggle completion

### Authentication (test_auth.py)
- ✅ Valid JWT token authentication
- ✅ Missing token handling
- ✅ Invalid token format handling
- ✅ Expired token handling
- ✅ User isolation enforcement
- ✅ Authorization header validation

### Main Endpoints (test_main.py)
- ✅ Root endpoint (/)
- ✅ Health check endpoint (/health)
- ✅ 404 handling for invalid endpoints

### Exception Handling (test_exceptions.py)
- ✅ TaskNotFoundException (404)
- ✅ UnauthorizedException (401)
- ✅ ValidationException (400)
- ✅ Request validation errors (422)

## Test Fixtures

### Database Fixtures
- `session` - In-memory SQLite database session
- `client` - FastAPI test client with overridden dependencies

### User Fixtures
- `test_user` - Primary test user
- `test_user_2` - Secondary test user for authorization tests

### Authentication Fixtures
- `auth_token` - Valid JWT token for test_user
- `auth_token_user_2` - Valid JWT token for test_user_2
- `auth_headers` - Authorization headers for test_user
- `auth_headers_user_2` - Authorization headers for test_user_2

### Task Fixtures
- `test_task` - Single test task
- `test_tasks` - Multiple test tasks (3 tasks with different statuses)

## Test Categories

### Unit Tests
Tests individual components in isolation:
- Model validation
- Schema validation
- Exception handling

### Integration Tests
Tests API endpoints with database:
- CRUD operations
- Authentication flow
- User isolation

### Security Tests
Tests security features:
- JWT authentication
- User authorization
- Input validation
- SQL injection prevention (via ORM)

## Best Practices

1. **Isolation**: Each test is independent and doesn't affect others
2. **In-Memory Database**: Tests use SQLite in-memory for speed
3. **Fixtures**: Reusable test data via pytest fixtures
4. **Descriptive Names**: Test names clearly describe what they test
5. **Assertions**: Multiple assertions to verify complete behavior
6. **Coverage**: Aim for >80% code coverage

## Common Test Patterns

### Testing Success Cases
```python
def test_create_task_success(client, test_user, auth_headers):
    response = client.post(
        f"/api/{test_user.id}/",
        json={"title": "Test", "completed": False},
        headers=auth_headers
    )
    assert response.status_code == 200
    assert response.json()["title"] == "Test"
```

### Testing Error Cases
```python
def test_create_task_unauthorized(client, test_user, auth_headers_user_2):
    response = client.post(
        f"/api/{test_user.id}/",
        json={"title": "Test", "completed": False},
        headers=auth_headers_user_2
    )
    assert response.status_code == 401
```

### Testing Validation
```python
def test_create_task_invalid_title(client, test_user, auth_headers):
    response = client.post(
        f"/api/{test_user.id}/",
        json={"title": "", "completed": False},
        headers=auth_headers
    )
    assert response.status_code == 400
```

## Continuous Integration

These tests are designed to run in CI/CD pipelines:
- Fast execution (in-memory database)
- No external dependencies
- Deterministic results
- Clear failure messages

## Troubleshooting

### Import Errors
If you get import errors, make sure you're running pytest from the backend directory:
```bash
cd backend
pytest
```

### Database Errors
Tests use in-memory SQLite, so no database setup is needed. If you get database errors, check that SQLModel is properly installed.

### Authentication Errors
If authentication tests fail, verify that the SECRET_KEY in config.py is set correctly.

## Next Steps

After running tests:
1. Review coverage report: `open htmlcov/index.html`
2. Fix any failing tests
3. Add tests for new features
4. Maintain >80% coverage
