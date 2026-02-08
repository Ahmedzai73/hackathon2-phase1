import pytest
from src.todo_app.services import TodoService
from src.todo_app.models import Task


class TestTodoService:
    """Tests for the TodoService class."""

    def test_initial_state(self):
        """Test that service starts with empty storage."""
        service = TodoService()

        assert service.get_task_count() == 0
        assert service.get_completed_task_count() == 0
        assert service.get_pending_task_count() == 0
        assert len(service.get_tasks()) == 0

    def test_add_task_success(self):
        """Test adding a task successfully."""
        service = TodoService()

        task = service.add_task("Test Task", "Test Description")

        assert task.id == 1
        assert task.title == "Test Task"
        assert task.description == "Test Description"
        assert task.completed is False
        assert service.get_task_count() == 1
        assert service.get_pending_task_count() == 1

    def test_add_task_without_description(self):
        """Test adding a task without description."""
        service = TodoService()

        task = service.add_task("Test Task")

        assert task.id == 1
        assert task.title == "Test Task"
        assert task.description == ""
        assert service.get_task_count() == 1

    def test_add_multiple_tasks_unique_ids(self):
        """Test that multiple tasks get unique IDs."""
        service = TodoService()

        task1 = service.add_task("Task 1")
        task2 = service.add_task("Task 2")
        task3 = service.add_task("Task 3")

        assert task1.id == 1
        assert task2.id == 2
        assert task3.id == 3
        assert service.get_task_count() == 3

    def test_get_tasks_empty(self):
        """Test getting tasks when none exist."""
        service = TodoService()

        tasks = service.get_tasks()

        assert len(tasks) == 0

    def test_get_tasks_all(self):
        """Test getting all tasks."""
        service = TodoService()
        service.add_task("Task 1")
        service.add_task("Task 2", "Description 2")

        tasks = service.get_tasks()

        assert len(tasks) == 2
        assert tasks[0].title == "Task 1"
        assert tasks[1].title == "Task 2"

    def test_get_tasks_filter_pending(self):
        """Test getting only pending tasks."""
        service = TodoService()
        task1 = service.add_task("Pending Task")
        task2 = service.add_task("Completed Task")
        service.toggle_task_completion(task2.id)  # Mark as completed

        pending_tasks = service.get_tasks('pending')

        assert len(pending_tasks) == 1
        assert pending_tasks[0].title == "Pending Task"
        assert not pending_tasks[0].completed

    def test_get_tasks_filter_completed(self):
        """Test getting only completed tasks."""
        service = TodoService()
        task1 = service.add_task("Completed Task")
        task2 = service.add_task("Pending Task")
        service.toggle_task_completion(task1.id)  # Mark as completed

        completed_tasks = service.get_tasks('completed')

        assert len(completed_tasks) == 1
        assert completed_tasks[0].title == "Completed Task"
        assert completed_tasks[0].completed

    def test_get_tasks_filter_all_explicit(self):
        """Test getting all tasks with explicit 'all' filter."""
        service = TodoService()
        service.add_task("Task 1")
        task2 = service.add_task("Task 2")
        service.toggle_task_completion(task2.id)  # Mark one as completed

        all_tasks = service.get_tasks('all')

        assert len(all_tasks) == 2

    def test_get_task_by_id_found(self):
        """Test getting a task by ID when it exists."""
        service = TodoService()
        original_task = service.add_task("Test Task", "Description")

        retrieved_task = service.get_task_by_id(original_task.id)

        assert retrieved_task is not None
        assert retrieved_task.id == original_task.id
        assert retrieved_task.title == original_task.title
        assert retrieved_task.description == original_task.description

    def test_get_task_by_id_not_found(self):
        """Test getting a task by ID when it doesn't exist."""
        service = TodoService()

        retrieved_task = service.get_task_by_id(999)

        assert retrieved_task is None

    def test_update_task_success(self):
        """Test updating a task successfully."""
        service = TodoService()
        task = service.add_task("Original Title", "Original Description")

        success = service.update_task(task.id, "New Title", "New Description")

        assert success is True
        updated_task = service.get_task_by_id(task.id)
        assert updated_task.title == "New Title"
        assert updated_task.description == "New Description"

    def test_update_task_partial(self):
        """Test updating only title or description."""
        service = TodoService()
        task = service.add_task("Original Title", "Original Description")

        # Update only title
        success = service.update_task(task.id, title="New Title")

        assert success is True
        updated_task = service.get_task_by_id(task.id)
        assert updated_task.title == "New Title"
        assert updated_task.description == "Original Description"  # Should remain unchanged

    def test_update_task_only_description(self):
        """Test updating only description."""
        service = TodoService()
        task = service.add_task("Original Title", "Original Description")

        # Update only description
        success = service.update_task(task.id, description="New Description")

        assert success is True
        updated_task = service.get_task_by_id(task.id)
        assert updated_task.title == "Original Title"  # Should remain unchanged
        assert updated_task.description == "New Description"

    def test_update_task_not_found(self):
        """Test updating a task that doesn't exist."""
        service = TodoService()

        success = service.update_task(999, "New Title")

        assert success is False

    def test_update_task_invalid_title(self):
        """Test updating with invalid title raises error."""
        service = TodoService()
        task = service.add_task("Original Title")

        with pytest.raises(ValueError):
            service.update_task(task.id, title="")  # Invalid title

    def test_update_task_invalid_description(self):
        """Test updating with invalid description raises error."""
        service = TodoService()
        task = service.add_task("Original Title")

        with pytest.raises(ValueError):
            service.update_task(task.id, description="A" * 1001)  # Invalid description

    def test_delete_task_success(self):
        """Test deleting a task successfully."""
        service = TodoService()
        task = service.add_task("Test Task")

        success = service.delete_task(task.id)

        assert success is True
        assert service.get_task_by_id(task.id) is None
        assert service.get_task_count() == 0

    def test_delete_task_not_found(self):
        """Test deleting a task that doesn't exist."""
        service = TodoService()

        success = service.delete_task(999)

        assert success is False

    def test_toggle_task_completion_success(self):
        """Test toggling task completion successfully."""
        service = TodoService()
        task = service.add_task("Test Task")

        # Initially should be incomplete
        assert task.completed is False

        # Toggle to complete
        success = service.toggle_task_completion(task.id)

        assert success is True
        toggled_task = service.get_task_by_id(task.id)
        assert toggled_task.completed is True

    def test_toggle_task_completion_twice(self):
        """Test toggling task completion twice returns to original state."""
        service = TodoService()
        task = service.add_task("Test Task")

        # Initially incomplete
        assert task.completed is False

        # Toggle to complete
        service.toggle_task_completion(task.id)
        mid_task = service.get_task_by_id(task.id)
        assert mid_task.completed is True

        # Toggle back to incomplete
        success = service.toggle_task_completion(task.id)

        assert success is True
        final_task = service.get_task_by_id(task.id)
        assert final_task.completed is False

    def test_toggle_task_completion_not_found(self):
        """Test toggling completion for a task that doesn't exist."""
        service = TodoService()

        success = service.toggle_task_completion(999)

        assert success is False

    def test_counters_initially_zero(self):
        """Test that counters start at zero."""
        service = TodoService()

        assert service.get_task_count() == 0
        assert service.get_completed_task_count() == 0
        assert service.get_pending_task_count() == 0

    def test_counters_after_operations(self):
        """Test that counters update correctly after operations."""
        service = TodoService()

        # Add tasks
        task1 = service.add_task("Task 1")
        task2 = service.add_task("Task 2")
        task3 = service.add_task("Task 3")

        # Initially all pending
        assert service.get_task_count() == 3
        assert service.get_completed_task_count() == 0
        assert service.get_pending_task_count() == 3

        # Complete one task
        service.toggle_task_completion(task1.id)

        assert service.get_task_count() == 3
        assert service.get_completed_task_count() == 1
        assert service.get_pending_task_count() == 2

        # Complete another task
        service.toggle_task_completion(task2.id)

        assert service.get_task_count() == 3
        assert service.get_completed_task_count() == 2
        assert service.get_pending_task_count() == 1

        # Delete a task
        service.delete_task(task3.id)

        assert service.get_task_count() == 2
        assert service.get_completed_task_count() == 2
        assert service.get_pending_task_count() == 0