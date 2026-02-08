import io
import sys
from unittest.mock import Mock, patch
import pytest
from src.todo_app.ui import TodoCLI
from src.todo_app.services import TodoService


class TestTodoCLI:
    """Tests for the TodoCLI class."""

    def setup_method(self):
        """Set up a fresh service and CLI for each test."""
        self.service = TodoService()
        self.cli = TodoCLI(self.service)

    def test_initialization(self):
        """Test that CLI initializes correctly with a service."""
        assert self.cli.service is not None
        assert isinstance(self.cli.service, TodoService)

    def test_display_menu(self):
        """Test that menu displays without errors."""
        # Capture stdout to check that menu prints without errors
        captured_output = io.StringIO()
        sys.stdout = captured_output

        try:
            self.cli.display_menu()
            output = captured_output.getvalue()
            # Should contain menu options
            assert "TODO CONSOLE APP" in output
            assert "Add Task" in output
            assert "View Tasks" in output
            assert "Update Task" in output
            assert "Delete Task" in output
            assert "Mark Task Complete" in output
            assert "Exit" in output
        finally:
            sys.stdout = sys.__stdout__  # Restore stdout

    def test_handle_user_choice_add(self):
        """Test handling the add task choice."""
        # Mock user input to simulate adding a task
        with patch.object(self.cli, 'get_user_input', side_effect=['Test Title', 'Test Description']):
            with patch('sys.stdout', new_callable=io.StringIO) as mock_stdout:
                self.cli.add_task_ui()

        # Verify the task was added
        tasks = self.service.get_tasks()
        assert len(tasks) == 1
        assert tasks[0].title == "Test Title"
        assert tasks[0].description == "Test Description"

    def test_handle_user_choice_view(self):
        """Test handling the view tasks choice."""
        # Add a task first
        self.service.add_task("Test Task", "Test Description")

        # Mock user input for filter (empty for all)
        with patch.object(self.cli, 'get_user_input', return_value=''):
            with patch('sys.stdout', new_callable=io.StringIO) as mock_stdout:
                self.cli.view_tasks_ui()
                output = mock_stdout.getvalue()

        # Verify the task is displayed
        assert "Test Task" in output
        assert "Test Description" in output

    def test_handle_user_choice_view_with_filter(self):
        """Test viewing tasks with filter."""
        # Add tasks
        task1 = self.service.add_task("Pending Task", "")
        task2 = self.service.add_task("Completed Task", "")
        self.service.toggle_task_completion(task2.id)

        # Test pending filter
        with patch.object(self.cli, 'get_user_input', side_effect=['pending', '']):
            with patch('sys.stdout', new_callable=io.StringIO) as mock_stdout:
                self.cli.view_tasks_ui()
                output = mock_stdout.getvalue()

        assert "Pending Task" in output
        assert "Completed Task" not in output

    def test_add_task_ui_success(self):
        """Test adding a task via UI."""
        with patch.object(self.cli, 'get_user_input', side_effect=['New Task', 'Task Description']):
            with patch('sys.stdout', new_callable=io.StringIO):
                self.cli.add_task_ui()

        tasks = self.service.get_tasks()
        assert len(tasks) == 1
        assert tasks[0].title == "New Task"
        assert tasks[0].description == "Task Description"

    def test_add_task_ui_empty_title(self):
        """Test adding a task with empty title."""
        with patch.object(self.cli, 'get_user_input', side_effect=['', 'Some Description']):
            with patch('sys.stdout', new_callable=io.StringIO) as mock_stdout:
                self.cli.add_task_ui()
                output = mock_stdout.getvalue()

        # No task should be added
        assert self.service.get_task_count() == 0
        assert "cannot be empty" in output

    def test_add_task_ui_with_validation_error(self):
        """Test adding a task with invalid input."""
        long_title = "A" * 201  # Too long
        with patch.object(self.cli, 'get_user_input', side_effect=[long_title, 'Valid Description']):
            with patch('sys.stdout', new_callable=io.StringIO) as mock_stdout:
                self.cli.add_task_ui()
                output = mock_stdout.getvalue()

        # No task should be added
        assert self.service.get_task_count() == 0
        assert "Error adding task" in output

    def test_update_task_ui_success(self):
        """Test updating a task via UI."""
        # Add a task first
        task = self.service.add_task("Old Title", "Old Description")

        with patch.object(self.cli, 'get_user_input', side_effect=[
            str(task.id),           # task ID
            'New Title',           # new title
            'New Description'      # new description
        ]):
            with patch('sys.stdout', new_callable=io.StringIO):
                self.cli.update_task_ui()

        # Verify the task was updated
        updated_task = self.service.get_task_by_id(task.id)
        assert updated_task.title == "New Title"
        assert updated_task.description == "New Description"

    def test_update_task_ui_keep_current_values(self):
        """Test updating a task but keeping current values."""
        # Add a task first
        task = self.service.add_task("Old Title", "Old Description")

        with patch.object(self.cli, 'get_user_input', side_effect=[
            str(task.id),           # task ID
            '',                     # keep current title
            ''                      # keep current description
        ]):
            with patch('sys.stdout', new_callable=io.StringIO):
                self.cli.update_task_ui()

        # Verify the task values remained the same
        updated_task = self.service.get_task_by_id(task.id)
        assert updated_task.title == "Old Title"
        assert updated_task.description == "Old Description"

    def test_update_task_ui_nonexistent_task(self):
        """Test updating a non-existent task."""
        # First add a task so the UI doesn't show "No tasks available" message
        self.service.add_task("Existing Task")

        with patch.object(self.cli, 'get_user_input', side_effect=[
            '999',                  # non-existent task ID
        ]):
            with patch('sys.stdout', new_callable=io.StringIO) as mock_stdout:
                self.cli.update_task_ui()
                output = mock_stdout.getvalue()

        assert "No task found" in output

    def test_delete_task_ui_success(self):
        """Test deleting a task via UI."""
        # Add a task first
        task = self.service.add_task("Test Task", "Description")

        with patch.object(self.cli, 'get_user_input', side_effect=[
            str(task.id),           # task ID
            'yes'                   # confirm deletion
        ]):
            with patch('sys.stdout', new_callable=io.StringIO):
                self.cli.delete_task_ui()

        # Verify the task was deleted
        assert self.service.get_task_count() == 0

    def test_delete_task_ui_cancelled(self):
        """Test cancelling task deletion."""
        # Add a task first
        task = self.service.add_task("Test Task", "Description")

        with patch.object(self.cli, 'get_user_input', side_effect=[
            str(task.id),           # task ID
            'no'                    # cancel deletion
        ]):
            with patch('sys.stdout', new_callable=io.StringIO) as mock_stdout:
                self.cli.delete_task_ui()
                output = mock_stdout.getvalue()

        # Verify the task still exists
        assert self.service.get_task_count() == 1
        assert "cancelled" in output.lower()

    def test_delete_task_ui_nonexistent_task(self):
        """Test deleting a non-existent task."""
        # First add a task so the UI doesn't show "No tasks available" message
        self.service.add_task("Existing Task")

        with patch.object(self.cli, 'get_user_input', side_effect=[
            '999',                  # non-existent task ID
        ]):
            with patch('sys.stdout', new_callable=io.StringIO) as mock_stdout:
                self.cli.delete_task_ui()
                output = mock_stdout.getvalue()

        assert "No task found" in output

    def test_mark_complete_ui_success(self):
        """Test marking a task as complete via UI."""
        # Add a task first
        task = self.service.add_task("Test Task", "Description")
        assert not task.completed  # Should be initially incomplete

        with patch.object(self.cli, 'get_user_input', side_effect=[
            str(task.id),           # task ID
        ]):
            with patch('sys.stdout', new_callable=io.StringIO):
                self.cli.mark_complete_ui()

        # Verify the task status was toggled
        updated_task = self.service.get_task_by_id(task.id)
        assert updated_task.completed

    def test_mark_complete_ui_toggle_back(self):
        """Test toggling a task back to incomplete."""
        # Add and complete a task first
        task = self.service.add_task("Test Task", "Description")
        self.service.toggle_task_completion(task.id)
        assert task.completed  # Should be complete

        with patch.object(self.cli, 'get_user_input', side_effect=[
            str(task.id),           # task ID
        ]):
            with patch('sys.stdout', new_callable=io.StringIO):
                self.cli.mark_complete_ui()

        # Verify the task status was toggled back
        updated_task = self.service.get_task_by_id(task.id)
        assert not updated_task.completed

    def test_mark_complete_ui_nonexistent_task(self):
        """Test marking completion for a non-existent task."""
        # First add a task so the UI doesn't show "No tasks available" message
        self.service.add_task("Existing Task")

        with patch.object(self.cli, 'get_user_input', side_effect=[
            '999',                  # non-existent task ID
        ]):
            with patch('sys.stdout', new_callable=io.StringIO) as mock_stdout:
                self.cli.mark_complete_ui()
                output = mock_stdout.getvalue()

        assert "No task found" in output

    def test_handle_user_choice_valid_options(self):
        """Test handling various valid user choices."""
        # Test that valid choices return True (continue running)
        # We'll mock the UI methods to prevent them from trying to get user input
        with patch.object(self.cli, 'add_task_ui'), \
             patch.object(self.cli, 'view_tasks_ui'), \
             patch.object(self.cli, 'update_task_ui'), \
             patch.object(self.cli, 'delete_task_ui'), \
             patch.object(self.cli, 'mark_complete_ui'):

            assert self.cli.handle_user_choice('1') is True  # Add
            assert self.cli.handle_user_choice('2') is True  # View
            assert self.cli.handle_user_choice('3') is True  # Update
            assert self.cli.handle_user_choice('4') is True  # Delete
            assert self.cli.handle_user_choice('5') is True  # Mark complete
            assert self.cli.handle_user_choice('a') is True  # Add (alternative)
            assert self.cli.handle_user_choice('v') is True  # View (alternative)
            assert self.cli.handle_user_choice('u') is True  # Update (alternative)
            assert self.cli.handle_user_choice('d') is True  # Delete (alternative)
            assert self.cli.handle_user_choice('m') is True  # Mark (alternative)

    def test_handle_user_choice_exit(self):
        """Test handling exit choice."""
        # Test that exit choice returns False (stop running)
        assert self.cli.handle_user_choice('6') is False  # Exit
        assert self.cli.handle_user_choice('q') is False  # Quit (alternative)
        assert self.cli.handle_user_choice('exit') is False  # Exit (alternative)
        assert self.cli.handle_user_choice('quit') is False  # Quit (alternative)

    def test_handle_user_choice_invalid(self):
        """Test handling invalid choice."""
        # Test that invalid choice returns True (continue running) and shows error
        with patch('sys.stdout', new_callable=io.StringIO) as mock_stdout:
            result = self.cli.handle_user_choice('invalid')

        assert result is True  # Should continue running
        output = mock_stdout.getvalue()
        assert "Invalid choice" in output

    def test_display_message(self):
        """Test displaying a message."""
        with patch('sys.stdout', new_callable=io.StringIO) as mock_stdout:
            self.cli.display_message("Test message")
            output = mock_stdout.getvalue()

        assert "Test message" in output

    def test_no_tasks_available_messages(self):
        """Test UI behavior when no tasks exist."""
        # Test update with no tasks
        with patch.object(self.cli, 'get_user_input', return_value='1'):
            with patch('sys.stdout', new_callable=io.StringIO) as mock_stdout:
                self.cli.update_task_ui()
                output = mock_stdout.getvalue()

        assert "No tasks available to update" in output

        # Test delete with no tasks
        with patch.object(self.cli, 'get_user_input', return_value='1'):
            with patch('sys.stdout', new_callable=io.StringIO) as mock_stdout:
                self.cli.delete_task_ui()
                output = mock_stdout.getvalue()

        assert "No tasks available to delete" in output

        # Test mark complete with no tasks
        with patch.object(self.cli, 'get_user_input', return_value='1'):
            with patch('sys.stdout', new_callable=io.StringIO) as mock_stdout:
                self.cli.mark_complete_ui()
                output = mock_stdout.getvalue()

        assert "No tasks available to mark" in output