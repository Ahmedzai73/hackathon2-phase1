# Phase I: Todo In-Memory Python Console App Specification

## Project Overview

Build a command-line todo application that stores tasks in memory using Python. The application should implement all 5 Basic Level features as specified in the Hackathon II requirements.

## User Stories

### As a user, I want to add tasks
- So that I can keep track of things I need to do
- Given I am on the main menu
- When I select the "Add Task" option
- Then I should be prompted to enter a task title and description
- And the task should be added to my todo list

### As a user, I want to view my task list
- So that I can see all my pending and completed tasks
- Given I have added tasks to my list
- When I select the "View Tasks" option
- Then I should see a formatted list of all tasks with their status

### As a user, I want to update task details
- So that I can modify the title or description of existing tasks
- Given I have tasks in my list
- When I select the "Update Task" option
- Then I should be able to select a task and modify its details

### As a user, I want to delete tasks
- So that I can remove tasks I no longer need
- Given I have tasks in my list
- When I select the "Delete Task" option
- Then I should be able to select a task to remove from my list

### As a user, I want to mark tasks as complete/incomplete
- So that I can track my progress
- Given I have tasks in my list
- When I select the "Mark Task Complete" option
- Then I should be able to toggle the completion status of a task

## Functional Requirements

### FREQ-1: Add Task
- The system shall allow users to create new todo items
- Each task must have a title (required, 1-200 characters)
- Each task may have a description (optional, max 1000 characters)
- Each task shall have a unique ID
- Each task shall have a creation timestamp
- Each task shall have a completion status (default: incomplete)

### FREQ-2: View Task List
- The system shall display all tasks in a formatted manner
- Each task should show: ID, Title, Description (truncated if too long), Status, Created Date
- Tasks should be numbered for easy selection
- The system should show a count of total tasks and completed tasks

### FREQ-3: Update Task
- The system shall allow users to modify existing task details
- Users should be able to update the title and/or description
- The system shall validate that the title meets the required length constraints
- The system shall preserve the task's ID and timestamps

### FREQ-4: Delete Task
- The system shall allow users to remove tasks by ID
- The system shall confirm deletion before removing the task
- The system shall prevent deletion of non-existent tasks

### FREQ-5: Mark as Complete
- The system shall allow users to toggle the completion status of tasks
- The system shall update the completion status from complete to incomplete and vice versa
- The system shall prevent toggling status of non-existent tasks

## Non-Functional Requirements

### NFREQ-1: Performance
- The application should respond to user input within 100ms
- The application should start up in under 1 second
- The application should handle up to 1000 tasks in memory without significant performance degradation

### NFREQ-2: Usability
- The application shall provide a clear menu system for navigation
- The application shall provide helpful error messages when invalid input is provided
- The application shall provide clear feedback after each operation

### NFREQ-3: Reliability
- The application shall handle invalid user input gracefully
- The application shall prevent crashes due to user errors
- The application shall validate all user input before processing

### NFREQ-4: Security
- The application shall validate all user input to prevent injection or other security issues
- The application shall not persist data to disk (in-memory only for Phase I)

## Technical Requirements

### TECH-1: Implementation
- Language: Python 3.13+
- Dependencies: Standard library only (no external packages required for Phase I)
- Architecture: Object-oriented design with clear separation of concerns
- Data Storage: In-memory (using Python data structures)

### TECH-2: Code Quality
- All code shall follow PEP 8 style guidelines
- All functions and classes shall have appropriate docstrings
- Type hints shall be used where appropriate
- Error handling shall be implemented for all user input

### TECH-3: Project Structure
- Main application file: `src/todo_app/main.py`
- Data models: `src/todo_app/models.py`
- Business logic: `src/todo_app/services.py`
- User interface: `src/todo_app/ui.py`
- Tests: `tests/test_todo_app.py`

## Acceptance Criteria

### AC-1: Add Task Feature
- [ ] User can select "Add Task" from the main menu
- [ ] User is prompted for task title and description
- [ ] Task is created with a unique ID and timestamp
- [ ] Task appears in the task list
- [ ] Validation prevents empty titles
- [ ] Validation enforces character limits

### AC-2: View Task List Feature
- [ ] User can select "View Tasks" from the main menu
- [ ] All tasks are displayed with ID, Title, Status, and Created Date
- [ ] Completed tasks are visually distinguished from pending tasks
- [ ] Task count is displayed

### AC-3: Update Task Feature
- [ ] User can select "Update Task" from the main menu
- [ ] User can select a task by ID
- [ ] User can modify the title and/or description
- [ ] Updated task is reflected in the task list
- [ ] Validation prevents invalid updates

### AC-4: Delete Task Feature
- [ ] User can select "Delete Task" from the main menu
- [ ] User can select a task by ID
- [ ] Confirmation is required before deletion
- [ ] Task is removed from the task list
- [ ] Appropriate feedback is provided

### AC-5: Mark as Complete Feature
- [ ] User can select "Mark Complete" from the main menu
- [ ] User can select a task by ID
- [ ] Task completion status is toggled
- [ ] Updated status is reflected in the task list
- [ ] Appropriate feedback is provided

### AC-6: Overall Application
- [ ] Main menu provides clear navigation options
- [ ] Application handles invalid menu selections gracefully
- [ ] Application handles invalid input gracefully
- [ ] All error conditions are handled appropriately
- [ ] Application can be exited cleanly

## Domain Model

### Task Entity
- id: int (unique identifier)
- title: str (required, 1-200 characters)
- description: str (optional, max 1000 characters)
- completed: bool (default: False)
- created_at: datetime (automatically set on creation)
- updated_at: datetime (automatically updated when modified)

### TodoService
- Responsible for business logic operations on tasks
- Methods: add_task(), get_tasks(), get_task_by_id(), update_task(), delete_task(), toggle_task_completion()

### TodoCLI
- Responsible for user interface and input/output operations
- Provides menu system and handles user interactions
- Displays formatted task lists and messages

## Test Requirements

### Unit Tests
- Test all methods in the TodoService class
- Test all business logic independently
- Test edge cases and error conditions

### Integration Tests
- Test the complete workflow from user input to output
- Test the CLI interface functionality
- Test data flow between components

### Acceptance Tests
- Test all acceptance criteria scenarios
- Verify that user stories are satisfied
- Ensure the application behaves as specified