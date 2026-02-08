import pytest
from src.todo_app.services import TodoService
from src.todo_app.models import Task


class TestEdgeCases:
    """Test edge cases and error conditions."""

    def test_large_description_handling(self):
        """Test handling of maximum allowed description length."""
        service = TodoService()

        # Test exactly 1000 characters (boundary condition)
        max_desc = "A" * 1000
        task = service.add_task("Test Task", max_desc)

        assert len(task.description) == 1000
        assert task.description == max_desc

        # Test validation error for 1001 characters
        with pytest.raises(ValueError):
            service.add_task("Test Task", "A" * 1001)

    def test_large_title_handling(self):
        """Test handling of maximum allowed title length."""
        service = TodoService()

        # Test exactly 200 characters (boundary condition)
        max_title = "A" * 200
        task = service.add_task(max_title, "Description")

        assert len(task.title) == 200
        assert task.title == max_title

        # Test validation error for 201 characters
        with pytest.raises(ValueError):
            service.add_task("A" * 201, "Description")

    def test_minimal_title_handling(self):
        """Test handling of minimal allowed title length."""
        service = TodoService()

        # Test exactly 1 character (boundary condition)
        min_title = "A"
        task = service.add_task(min_title, "Description")

        assert len(task.title) == 1
        assert task.title == min_title

    def test_empty_description_handling(self):
        """Test handling of empty description."""
        service = TodoService()

        task = service.add_task("Test Task", "")

        assert task.description == ""

    def test_many_tasks_handling(self):
        """Test handling of many tasks."""
        service = TodoService()

        # Add 50 tasks
        tasks = []
        for i in range(50):
            task = service.add_task(f"Task {i}", f"Description {i}")
            tasks.append(task)

        assert service.get_task_count() == 50

        # Verify all tasks exist with correct IDs
        for i, task in enumerate(tasks):
            retrieved = service.get_task_by_id(task.id)
            assert retrieved is not None
            assert retrieved.title == f"Task {i}"
            assert retrieved.description == f"Description {i}"

    def test_task_completion_edge_cases(self):
        """Test edge cases for task completion."""
        service = TodoService()

        task = service.add_task("Test Task", "Description")

        # Toggle completion multiple times
        for _ in range(10):
            initial_status = task.completed
            service.toggle_task_completion(task.id)
            task = service.get_task_by_id(task.id)  # Refresh from service
            assert task.completed != initial_status

            # Toggle back
            service.toggle_task_completion(task.id)
            task = service.get_task_by_id(task.id)  # Refresh from service
            assert task.completed == initial_status

    def test_service_reset_behavior(self):
        """Test behavior of a fresh service instance."""
        service = TodoService()

        # Initially empty
        assert service.get_task_count() == 0
        assert service.get_completed_task_count() == 0
        assert service.get_pending_task_count() == 0
        assert len(service.get_tasks()) == 0
        assert len(service.get_tasks('pending')) == 0
        assert len(service.get_tasks('completed')) == 0

    def test_task_id_uniqueness(self):
        """Test that task IDs are unique."""
        service = TodoService()

        tasks = []
        for i in range(10):
            task = service.add_task(f"Task {i}", f"Description {i}")
            tasks.append(task)

        # Check all IDs are unique
        ids = [task.id for task in tasks]
        assert len(ids) == len(set(ids))  # Set removes duplicates

        # Check IDs are sequential starting from 1
        assert sorted(ids) == list(range(1, 11))

    def test_concurrent_operations_simulation(self):
        """Test simulating concurrent operations (in practice, this is sequential but covers multiple operations)."""
        service = TodoService()

        # Add multiple tasks
        for i in range(5):
            service.add_task(f"Task {i}", f"Description {i}")

        # Update some tasks
        for i in range(0, 5, 2):  # Update even-numbered tasks
            service.update_task(i + 1, f"Updated Task {i}", f"Updated Description {i}")  # IDs start from 1

        # Toggle completion of some tasks
        for i in range(1, 5, 2):  # Toggle odd-numbered tasks
            service.toggle_task_completion(i + 1)

        # Delete some tasks
        service.delete_task(2)  # Delete second task
        service.delete_task(4)  # Delete fourth task

        # Verify final state
        remaining_tasks = service.get_tasks()
        assert len(remaining_tasks) == 3  # Started with 5, deleted 2

        # Count completed vs pending
        completed = service.get_completed_task_count()
        pending = service.get_pending_task_count()
        assert completed + pending == 3