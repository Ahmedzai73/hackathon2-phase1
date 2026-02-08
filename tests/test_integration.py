import pytest
from unittest.mock import patch, MagicMock
from src.todo_app.main import main, create_app
from src.todo_app.ui import TodoCLI
from src.todo_app.services import TodoService


class TestIntegration:
    """Integration tests for the application components."""

    def test_create_app(self):
        """Test that create_app returns a properly configured application."""
        app = create_app()

        assert app is not None
        # Check if it's a TodoCLI instance by name since imports might differ
        assert type(app).__name__ == 'TodoCLI'
        assert hasattr(app, 'service')
        assert app.service is not None
        # Check if service is a TodoService instance by name
        assert type(app.service).__name__ == 'TodoService'

    def test_main_function_with_mocked_run(self):
        """Test the main function with mocked run to avoid infinite loop."""
        with patch('src.todo_app.main.create_app') as mock_create_app:
            mock_app = MagicMock()
            mock_create_app.return_value = mock_app

            # Call main function
            main()

            # Verify that create_app was called
            mock_create_app.assert_called_once()

            # Verify that the app's run method was called
            mock_app.run.assert_called_once()

    def test_end_to_end_workflow(self):
        """Test a complete workflow from service to UI."""
        # Create service
        service = TodoService()

        # Add a task using service
        task = service.add_task("Test Task", "Test Description")

        # Verify task was added
        assert task.title == "Test Task"
        assert task.description == "Test Description"
        assert task.completed is False

        # Verify we can retrieve it
        retrieved_task = service.get_task_by_id(task.id)
        assert retrieved_task is not None
        assert retrieved_task.id == task.id

        # Update the task
        update_result = service.update_task(task.id, "Updated Task", "Updated Description")
        assert update_result is True

        # Verify update
        updated_task = service.get_task_by_id(task.id)
        assert updated_task.title == "Updated Task"
        assert updated_task.description == "Updated Description"

        # Toggle completion
        toggle_result = service.toggle_task_completion(task.id)
        assert toggle_result is True

        # Verify completion status changed
        toggled_task = service.get_task_by_id(task.id)
        assert toggled_task.completed is True

        # Verify counters
        assert service.get_task_count() == 1
        assert service.get_completed_task_count() == 1
        assert service.get_pending_task_count() == 0

    def test_service_filters(self):
        """Test that service filters work correctly."""
        service = TodoService()

        # Add tasks
        task1 = service.add_task("Pending Task 1", "Description 1")
        task2 = service.add_task("Pending Task 2", "Description 2")
        task3 = service.add_task("Completed Task", "Description 3")

        # Complete one task
        service.toggle_task_completion(task3.id)

        # Test get all tasks
        all_tasks = service.get_tasks()
        assert len(all_tasks) == 3

        # Test get pending tasks
        pending_tasks = service.get_tasks('pending')
        assert len(pending_tasks) == 2
        for task in pending_tasks:
            assert not task.completed

        # Test get completed tasks
        completed_tasks = service.get_tasks('completed')
        assert len(completed_tasks) == 1
        for task in completed_tasks:
            assert task.completed

    def test_cli_and_service_integration(self):
        """Test that CLI and service work together properly."""
        service = TodoService()
        cli = TodoCLI(service)

        # Verify CLI has access to service
        assert cli.service is service

        # Test adding a task through service and retrieving via CLI's service
        task = cli.service.add_task("CLI Integration Task", "Testing CLI-Service integration")

        # Verify task exists
        retrieved_task = cli.service.get_task_by_id(task.id)
        assert retrieved_task is not None
        assert retrieved_task.title == "CLI Integration Task"

        # Test updating through service
        update_success = cli.service.update_task(task.id, "Updated CLI Task", "Updated description")
        assert update_success is True

        # Verify update worked
        updated_task = cli.service.get_task_by_id(task.id)
        assert updated_task.title == "Updated CLI Task"

        # Test deletion through service
        delete_success = cli.service.delete_task(task.id)
        assert delete_success is True

        # Verify deletion
        deleted_task = cli.service.get_task_by_id(task.id)
        assert deleted_task is None