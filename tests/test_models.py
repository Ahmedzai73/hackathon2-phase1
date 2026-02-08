import pytest
from datetime import datetime
from src.todo_app.models import Task


class TestTask:
    """Tests for the Task model."""

    def test_task_creation_valid_data(self):
        """Test creating a task with valid data."""
        task = Task(id=1, title="Test Task", description="Test Description")

        assert task.id == 1
        assert task.title == "Test Task"
        assert task.description == "Test Description"
        assert task.completed is False
        assert isinstance(task.created_at, datetime)
        assert isinstance(task.updated_at, datetime)

    def test_task_creation_defaults(self):
        """Test creating a task with default values."""
        task = Task(id=1, title="Test Task")

        assert task.id == 1
        assert task.title == "Test Task"
        assert task.description == ""
        assert task.completed is False

    def test_task_creation_auto_timestamps(self):
        """Test that timestamps are set automatically."""
        task = Task(id=1, title="Test Task")

        assert isinstance(task.created_at, datetime)
        assert isinstance(task.updated_at, datetime)
        # created_at and updated_at should be the same initially
        assert task.created_at == task.updated_at

    def test_validate_title_valid(self):
        """Test title validation with valid titles."""
        # Valid title with 1 character
        assert Task.validate_title("A") is True

        # Valid title with 200 characters
        long_title = "A" * 200
        assert Task.validate_title(long_title) is True

        # Valid title with middle length
        assert Task.validate_title("Valid Title") is True

    def test_validate_title_invalid(self):
        """Test title validation with invalid titles."""
        # Empty title
        assert Task.validate_title("") is False

        # Title too long (201 characters)
        long_title = "A" * 201
        assert Task.validate_title(long_title) is False

        # Non-string input
        assert Task.validate_title(None) is False
        assert Task.validate_title(123) is False

    def test_validate_description_valid(self):
        """Test description validation with valid descriptions."""
        # Empty description (valid)
        assert Task.validate_description("") is True

        # Valid description with 1000 characters
        long_desc = "A" * 1000
        assert Task.validate_description(long_desc) is True

        # Valid description with shorter length
        assert Task.validate_description("Valid Description") is True

    def test_validate_description_invalid(self):
        """Test description validation with invalid descriptions."""
        # Description too long (1001 characters)
        long_desc = "A" * 1001
        assert Task.validate_description(long_desc) is False

        # Non-string input
        assert Task.validate_description(None) is False
        assert Task.validate_description(123) is False

    def test_update_timestamp(self):
        """Test updating the task timestamp."""
        task = Task(id=1, title="Test Task")
        original_time = task.updated_at

        # Wait a moment to ensure time difference
        import time
        time.sleep(0.001)  # Sleep for 1ms to ensure time difference

        task.update_timestamp()

        # updated_at should be different and later than original
        assert task.updated_at > original_time

    def test_to_dict(self):
        """Test converting task to dictionary."""
        task = Task(id=1, title="Test Task", description="Test Description")
        task_dict = task.to_dict()

        assert task_dict['id'] == 1
        assert task_dict['title'] == "Test Task"
        assert task_dict['description'] == "Test Description"
        assert task_dict['completed'] is False
        assert 'created_at' in task_dict
        assert 'updated_at' in task_dict
        assert isinstance(task_dict['created_at'], str)  # ISO format string

    def test_str_representation(self):
        """Test string representation of task."""
        task = Task(id=1, title="Test Task", description="A longer description for testing")
        str_repr = str(task)

        assert "#1" in str_repr
        assert "Test Task" in str_repr
        assert "A longer description" in str_repr
        assert "○" in str_repr  # Incomplete task marker

    def test_str_representation_completed(self):
        """Test string representation of completed task."""
        task = Task(id=1, title="Test Task", description="A longer description for testing", completed=True)
        str_repr = str(task)

        assert "#1" in str_repr
        assert "Test Task" in str_repr
        assert "A longer description" in str_repr
        assert "✓" in str_repr  # Completed task marker

    def test_str_representation_long_description_truncated(self):
        """Test string representation truncates long descriptions."""
        long_desc = "A" * 60  # Longer than the 50 char limit in __str__
        task = Task(id=1, title="Test Task", description=long_desc)
        str_repr = str(task)

        assert "#1" in str_repr
        assert "Test Task" in str_repr
        assert "..." in str_repr  # Indicates truncation

    def test_task_creation_invalid_title_raises_error(self):
        """Test that creating a task with invalid title raises ValueError."""
        with pytest.raises(ValueError):
            Task(id=1, title="")  # Empty title

        with pytest.raises(ValueError):
            Task(id=1, title="A" * 201)  # Title too long

    def test_task_creation_invalid_description_raises_error(self):
        """Test that creating a task with invalid description raises ValueError."""
        with pytest.raises(ValueError):
            Task(id=1, title="Valid Title", description="A" * 1001)  # Description too long