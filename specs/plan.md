# Phase I: Todo In-Memory Python Console App Implementation Plan

## Architecture Overview

The application will follow a clean architecture pattern with clear separation of concerns:

```
┌─────────────────┐    ┌─────────────────┐    ┌─────────────────┐
│   UI Layer      │───▶│  Service Layer  │───▶│  Data Layer     │
│  (CLI Interface)│    │ (Business Logic)│    │ (Task Storage)  │
└─────────────────┘    └─────────────────┘    └─────────────────┘
```

## Component Design

### 1. Task Model (`src/todo_app/models.py`)
**Responsibility**: Define the Task entity with validation and business rules

**Attributes**:
- id: int (unique identifier)
- title: str (1-200 characters)
- description: str (optional, max 1000 characters)
- completed: bool (default: False)
- created_at: datetime (set on creation)
- updated_at: datetime (updated on modification)

**Methods**:
- validate_title(title): Validates title length
- validate_description(description): Validates description length
- update_timestamp(): Updates the updated_at timestamp

### 2. TodoService (`src/todo_app/services.py`)
**Responsibility**: Handle all business logic for task operations

**Methods**:
- add_task(title: str, description: str = "") -> Task: Creates and stores a new task
- get_tasks(status_filter: Optional[str] = None) -> List[Task]: Returns all tasks or filtered by status
- get_task_by_id(task_id: int) -> Optional[Task]: Returns a specific task or None
- update_task(task_id: int, title: str = None, description: str = None) -> bool: Updates task details
- delete_task(task_id: int) -> bool: Removes a task from storage
- toggle_task_completion(task_id: int) -> bool: Toggles completion status
- _generate_next_id() -> int: Generates unique IDs for tasks

**Storage**:
- In-memory storage using a dictionary with task_id as key
- Auto-incrementing ID counter

### 3. TodoCLI (`src/todo_app/ui.py`)
**Responsibility**: Handle user interface and input/output operations

**Methods**:
- run(): Main application loop
- display_menu(): Shows available options
- handle_user_choice(choice: str): Processes menu selection
- add_task_ui(): Handles task creation flow
- view_tasks_ui(): Displays formatted task list
- update_task_ui(): Handles task update flow
- delete_task_ui(): Handles task deletion flow
- mark_complete_ui(): Handles completion toggle flow
- get_user_input(prompt: str) -> str: Safely gets user input
- display_message(message: str): Shows messages to user

### 4. Main Application (`src/todo_app/main.py`)
**Responsibility**: Entry point and application initialization

**Functions**:
- main(): Entry point function
- create_app(): Initializes service and CLI components

## Interface Design

### Task Model Interface
```python
class Task:
    def __init__(self, id: int, title: str, description: str = "") -> None
    def validate_title(self, title: str) -> bool
    def validate_description(self, description: str) -> bool
    def update_timestamp(self) -> None
    def to_dict(self) -> dict
    def __str__(self) -> str
```

### TodoService Interface
```python
class TodoService:
    def __init__(self) -> None
    def add_task(self, title: str, description: str = "") -> Task
    def get_tasks(self, status_filter: Optional[str] = None) -> List[Task]
    def get_task_by_id(self, task_id: int) -> Optional[Task]
    def update_task(self, task_id: int, title: str = None, description: str = None) -> bool
    def delete_task(self, task_id: int) -> bool
    def toggle_task_completion(self, task_id: int) -> bool
```

### TodoCLI Interface
```python
class TodoCLI:
    def __init__(self, service: TodoService) -> None
    def run(self) -> None
    def display_menu(self) -> None
    def handle_user_choice(self, choice: str) -> bool
    def add_task_ui(self) -> None
    def view_tasks_ui(self) -> None
    def update_task_ui(self) -> None
    def delete_task_ui(self) -> None
    def mark_complete_ui(self) -> None
```

## Implementation Sequence

### Phase 1: Core Data Model
1. Create `src/todo_app/` directory structure
2. Implement `models.py` with Task class
3. Add validation methods and tests for Task model
4. Verify Task creation and validation work correctly

### Phase 2: Business Logic Layer
1. Implement `services.py` with TodoService class
2. Add in-memory storage mechanism
3. Implement all CRUD operations with proper error handling
4. Add tests for all service methods
5. Verify business logic works correctly

### Phase 3: User Interface Layer
1. Implement `ui.py` with TodoCLI class
2. Create menu system with all required options
3. Implement UI methods for each operation
4. Add input validation and error handling
5. Add tests for UI methods

### Phase 4: Integration and Main Entry Point
1. Implement `main.py` with proper entry point
2. Integrate all components together
3. Add command-line entry point
4. Test complete application flow
5. Refine user experience

## Error Handling Strategy

### Input Validation
- Validate all user input before processing
- Provide clear error messages for invalid input
- Prevent application crashes from invalid data

### Operation Validation
- Check if tasks exist before operations
- Handle edge cases (empty lists, invalid IDs)
- Provide appropriate feedback for all scenarios

### Exception Handling
- Wrap risky operations in try-catch blocks
- Log errors appropriately for debugging
- Maintain application stability

## Testing Strategy

### Unit Tests
- Test Task model validation methods
- Test all TodoService methods individually
- Test edge cases and error conditions
- Achieve >90% code coverage for business logic

### Integration Tests
- Test integration between components
- Test complete user workflows
- Verify data flow between layers

### User Interface Tests
- Test CLI menu navigation
- Test all user interaction paths
- Verify proper error handling in UI

## Dependencies and Environment

### Runtime Dependencies
- Python 3.13+ (standard library only)
- No external packages required for Phase I

### Development Dependencies
- pytest for testing
- mypy for type checking
- black for code formatting
- flake8 for linting

## Project Structure
```
todo-app/
├── src/
│   └── todo_app/
│       ├── __init__.py
│       ├── models.py      # Task model
│       ├── services.py    # Business logic
│       ├── ui.py          # User interface
│       └── main.py        # Entry point
├── tests/
│   ├── __init__.py
│   └── test_todo_app.py
├── specs/
│   ├── spec.md          # Requirements
│   └── plan.md          # This file
├── .specify/
├── .claude/
├── CLAUDE.md
├── pyproject.toml       # Project configuration
└── README.md
```

## Quality Assurance

### Code Quality
- Follow PEP 8 style guidelines
- Include type hints for all public methods
- Add comprehensive docstrings
- Write clean, readable code

### Performance Considerations
- Optimize data structures for common operations
- Minimize memory usage for task storage
- Ensure responsive UI with minimal delays

### Security Considerations
- Validate all user input to prevent injection
- Sanitize output to prevent display issues
- No external data persistence for Phase I

## Deployment Strategy

### Local Installation
- Use pip for installation (pip install -e .)
- Create console script entry point
- Ensure cross-platform compatibility

### Distribution
- Package as wheel distribution
- Include all necessary metadata
- Provide clear installation instructions