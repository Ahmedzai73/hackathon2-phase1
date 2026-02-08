from typing import List, Optional
from .models import Task


class TodoService:
    """
    Service layer for managing todo tasks with business logic.

    This service handles all operations related to tasks including
    creation, retrieval, updating, deletion, and status management.
    """

    def __init__(self) -> None:
        """Initialize the service with empty in-memory storage."""
        self._tasks: dict[int, Task] = {}
        self._next_id: int = 1

    def add_task(self, title: str, description: str = "") -> Task:
        """
        Create and store a new task.

        Args:
            title: The title of the task (1-200 characters)
            description: Optional description of the task (max 1000 characters)

        Returns:
            The newly created Task object

        Raises:
            ValueError: If title or description validation fails
            RuntimeError: If there's an issue generating a unique ID
        """
        # Validate inputs
        if not Task.validate_title(title):
            raise ValueError(f"Title must be 1-200 characters, got {len(title) if title else 0}")

        if not Task.validate_description(description):
            raise ValueError(f"Description must be max 1000 characters, got {len(description)}")

        # Generate unique ID
        task_id = self._generate_next_id()

        # Check for potential ID collision (though unlikely with our implementation)
        if task_id in self._tasks:
            raise RuntimeError(f"ID collision detected: Task with ID {task_id} already exists")

        # Create and store the task
        task = Task(
            id=task_id,
            title=title,
            description=description
        )

        self._tasks[task_id] = task
        return task

    def get_tasks(self, status_filter: Optional[str] = None) -> List[Task]:
        """
        Retrieve all tasks or filter by status.

        Args:
            status_filter: Optional filter ('all', 'pending', 'completed')
                          If None, returns all tasks

        Returns:
            List of tasks matching the filter criteria
        """
        tasks = list(self._tasks.values())

        if status_filter == 'pending':
            return [task for task in tasks if not task.completed]
        elif status_filter == 'completed':
            return [task for task in tasks if task.completed]
        else:  # 'all' or None
            return tasks

    def get_task_by_id(self, task_id: int) -> Optional[Task]:
        """
        Retrieve a specific task by its ID.

        Args:
            task_id: The ID of the task to retrieve

        Returns:
            The task if found, None otherwise
        """
        return self._tasks.get(task_id)

    def update_task(self, task_id: int, title: str = None, description: str = None) -> bool:
        """
        Update the details of an existing task.

        Args:
            task_id: The ID of the task to update
            title: New title (optional, 1-200 characters)
            description: New description (optional, max 1000 characters)

        Returns:
            True if the task was updated, False if task was not found

        Raises:
            ValueError: If title or description validation fails
        """
        task = self.get_task_by_id(task_id)
        if not task:
            return False

        # Validate and update title if provided
        if title is not None:
            if not Task.validate_title(title):
                raise ValueError(f"Title must be 1-200 characters, got {len(title) if title else 0}")
            task.title = title

        # Validate and update description if provided
        if description is not None:
            if not Task.validate_description(description):
                raise ValueError(f"Description must be max 1000 characters, got {len(description)}")
            task.description = description

        # Update the timestamp
        task.update_timestamp()
        return True

    def delete_task(self, task_id: int) -> bool:
        """
        Remove a task from storage.

        Args:
            task_id: The ID of the task to delete

        Returns:
            True if the task was deleted, False if task was not found
        """
        if task_id in self._tasks:
            del self._tasks[task_id]
            return True
        return False

    def toggle_task_completion(self, task_id: int) -> bool:
        """
        Toggle the completion status of a task.

        Args:
            task_id: The ID of the task to toggle

        Returns:
            True if the task status was toggled, False if task was not found
        """
        task = self.get_task_by_id(task_id)
        if not task:
            return False

        task.completed = not task.completed
        task.update_timestamp()
        return True

    def _generate_next_id(self) -> int:
        """
        Generate the next unique ID for a task.

        Returns:
            The next available ID
        """
        current_id = self._next_id
        self._next_id += 1
        return current_id

    def get_task_count(self) -> int:
        """
        Get the total number of tasks.

        Returns:
            The total count of tasks
        """
        return len(self._tasks)

    def get_completed_task_count(self) -> int:
        """
        Get the number of completed tasks.

        Returns:
            The count of completed tasks
        """
        return sum(1 for task in self._tasks.values() if task.completed)

    def get_pending_task_count(self) -> int:
        """
        Get the number of pending tasks.

        Returns:
            The count of pending tasks
        """
        return sum(1 for task in self._tasks.values() if not task.completed)