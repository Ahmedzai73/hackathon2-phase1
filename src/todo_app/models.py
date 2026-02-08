from dataclasses import dataclass
from datetime import datetime
from typing import Optional


@dataclass
class Task:
    """
    Represents a todo task with title, description, and completion status.

    Attributes:
        id: Unique identifier for the task
        title: Task title (1-200 characters)
        description: Optional task description (max 1000 characters)
        completed: Boolean indicating completion status
        created_at: Timestamp when task was created
        updated_at: Timestamp when task was last updated
    """
    id: int
    title: str
    description: str = ""
    completed: bool = False
    created_at: datetime = None
    updated_at: datetime = None

    def __post_init__(self):
        """Initialize timestamps after object creation."""
        if self.created_at is None:
            self.created_at = datetime.now()
        if self.updated_at is None:
            self.updated_at = self.created_at

        # Validate inputs after initialization
        if not self.validate_title(self.title):
            raise ValueError(f"Title must be 1-200 characters, got {len(self.title)}")
        if not self.validate_description(self.description):
            raise ValueError(f"Description must be max 1000 characters, got {len(self.description)}")

    @staticmethod
    def validate_title(title: str) -> bool:
        """
        Validates that the title is between 1 and 200 characters.

        Args:
            title: The title to validate

        Returns:
            True if valid, False otherwise
        """
        if not isinstance(title, str):
            return False
        return 1 <= len(title) <= 200

    @staticmethod
    def validate_description(description: str) -> bool:
        """
        Validates that the description is no more than 1000 characters.

        Args:
            description: The description to validate

        Returns:
            True if valid, False otherwise
        """
        if not isinstance(description, str):
            return False
        return len(description) <= 1000

    def update_timestamp(self) -> None:
        """Updates the updated_at timestamp to the current time."""
        self.updated_at = datetime.now()

    def to_dict(self) -> dict:
        """
        Converts the task to a dictionary representation.

        Returns:
            Dictionary with all task attributes
        """
        return {
            'id': self.id,
            'title': self.title,
            'description': self.description,
            'completed': self.completed,
            'created_at': self.created_at.isoformat(),
            'updated_at': self.updated_at.isoformat()
        }

    def __str__(self) -> str:
        """
        Returns a human-readable string representation of the task.

        Returns:
            Formatted string showing task details
        """
        status = "✓" if self.completed else "○"
        return f"[{status}] #{self.id}: {self.title} - {self.description[:50]}{'...' if len(self.description) > 50 else ''}"