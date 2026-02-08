from typing import Optional
import sys
from .services import TodoService


class TodoCLI:
    """
    Command-line interface for the todo application.

    This class handles all user interactions, menu display, and input processing.
    """

    def __init__(self, service: TodoService) -> None:
        """
        Initialize the CLI with a TodoService.

        Args:
            service: The TodoService instance to use for operations
        """
        self.service = service

    def run(self) -> None:
        """Main application loop that runs until user exits."""
        print("Welcome to the Todo Console App!")
        print("=" * 40)

        while True:
            self.display_menu()
            choice = self.get_user_input("\nEnter your choice: ").strip().lower()

            if not self.handle_user_choice(choice):
                break

        print("\nThank you for using the Todo Console App!")

    def display_menu(self) -> None:
        """Display the main menu options."""
        print("\n" + "=" * 50)
        print("           TODO CONSOLE APP")
        print("=" * 50)
        print("1. ➕ Add Task")
        print("2. 📋 View Tasks")
        print("3. ✏️  Update Task")
        print("4. ❌ Delete Task")
        print("5. ✅ Mark Task Complete/Incomplete")
        print("6. 🚪 Exit")
        print("-" * 50)

        # Show task statistics
        total_tasks = self.service.get_task_count()
        completed_tasks = self.service.get_completed_task_count()
        pending_tasks = self.service.get_pending_task_count()

        print(f"📊 Statistics: Total: {total_tasks} | Pending: {pending_tasks} | Completed: {completed_tasks}")
        print("-" * 50)

    def handle_user_choice(self, choice: str) -> bool:
        """
        Process the user's menu choice.

        Args:
            choice: The user's menu selection

        Returns:
            True to continue running, False to exit
        """
        if choice in ['1', 'add', 'a']:
            self.add_task_ui()
        elif choice in ['2', 'view', 'v']:
            self.view_tasks_ui()
        elif choice in ['3', 'update', 'u']:
            self.update_task_ui()
        elif choice in ['4', 'delete', 'd']:
            self.delete_task_ui()
        elif choice in ['5', 'mark', 'm']:
            self.mark_complete_ui()
        elif choice in ['6', 'exit', 'quit', 'q']:
            return False
        else:
            self.display_message("Invalid choice. Please select a valid option (1-6).")

        return True

    def add_task_ui(self) -> None:
        """Handle the task creation flow."""
        try:
            print("\n--- Add New Task ---")
            title = self.get_user_input("Enter task title: ").strip()

            if not title:
                self.display_message("Task title cannot be empty.")
                return

            description = self.get_user_input("Enter task description (optional, press Enter to skip): ").strip()

            task = self.service.add_task(title, description)
            self.display_message(f"Task added successfully! ID: {task.id}")
        except ValueError as e:
            self.display_message(f"Error adding task: {str(e)}")
        except Exception as e:
            self.display_message(f"Unexpected error adding task: {str(e)}")
        except KeyboardInterrupt:
            self.display_message("\nTask addition cancelled.")

    def view_tasks_ui(self) -> None:
        """Display the formatted task list."""
        print("\n📋 --- View Tasks ---")

        # Ask for filter preference
        filter_choice = self.get_user_input("Filter (all/pending/completed) or press Enter for all: ").strip().lower()

        if filter_choice.startswith('p'):
            status_filter = 'pending'
        elif filter_choice.startswith('c'):
            status_filter = 'completed'
        else:
            status_filter = 'all'

        tasks = self.service.get_tasks(status_filter)

        if not tasks:
            if status_filter == 'all':
                self.display_message("📭 No tasks found.")
            elif status_filter == 'pending':
                self.display_message("📭 No pending tasks found.")
            else:
                self.display_message("📭 No completed tasks found.")
            return

        print(f"\n📊 Showing {status_filter.upper()} tasks ({len(tasks)} total):")
        print("┌────┬────────┬─────────────────────────┬──────────────────────────────┐")
        print(f"│ {'ID':<2} │ {'Status':<6} │ {'Title':<21} │ {'Description':<28} │")
        print("├────┼────────┼─────────────────────────┼──────────────────────────────┤")

        for task in tasks:
            status = "✅ Done" if task.completed else "⏳ Pending"
            title = task.title[:19] + ".." if len(task.title) > 19 else task.title
            desc = task.description[:26] + ".." if len(task.description) > 26 else task.description
            print(f"│ {task.id:<2} │ {status:<6} │ {title:<19} │ {desc:<26} │")

        print("└────┴────────┴─────────────────────────┴──────────────────────────────┘")
        print(f"📈 Total: {len(tasks)} tasks | 📊 Pending: {self.service.get_pending_task_count()} | ✅ Completed: {self.service.get_completed_task_count()}")

    def update_task_ui(self) -> None:
        """Handle the task update flow."""
        try:
            print("\n--- Update Task ---")

            if self.service.get_task_count() == 0:
                self.display_message("No tasks available to update.")
                return

            self._display_task_list_preview()

            task_id_str = self.get_user_input("Enter task ID to update: ").strip()
            if not task_id_str.isdigit():
                self.display_message("Invalid task ID. Please enter a number.")
                return

            try:
                task_id = int(task_id_str)
            except ValueError:
                self.display_message("Invalid task ID format. Please enter a valid number.")
                return

            task = self.service.get_task_by_id(task_id)

            if not task:
                self.display_message(f"No task found with ID {task_id}.")
                return

            print(f"\nCurrent task: [{ '✓' if task.completed else '○' }] #{task.id}: {task.title}")
            print(f"Current description: {task.description}")

            new_title = self.get_user_input(f"Enter new title (current: '{task.title}', press Enter to keep current): ").strip()
            if new_title == "":
                new_title = task.title  # Keep current title if empty input

            new_description = self.get_user_input(f"Enter new description (current: '{task.description}', press Enter to keep current): ").strip()
            if new_description == "":
                new_description = task.description  # Keep current description if empty input

            success = self.service.update_task(task_id, new_title, new_description)

            if success:
                self.display_message(f"Task #{task_id} updated successfully!")
            else:
                self.display_message(f"Failed to update task #{task_id}.")
        except ValueError as e:
            self.display_message(f"Error updating task: {str(e)}")
        except Exception as e:
            self.display_message(f"Unexpected error updating task: {str(e)}")
        except KeyboardInterrupt:
            self.display_message("\nTask update cancelled.")

    def delete_task_ui(self) -> None:
        """Handle the task deletion flow."""
        try:
            print("\n--- Delete Task ---")

            if self.service.get_task_count() == 0:
                self.display_message("No tasks available to delete.")
                return

            self._display_task_list_preview()

            task_id_str = self.get_user_input("Enter task ID to delete: ").strip()
            if not task_id_str.isdigit():
                self.display_message("Invalid task ID. Please enter a number.")
                return

            try:
                task_id = int(task_id_str)
            except ValueError:
                self.display_message("Invalid task ID format. Please enter a valid number.")
                return

            task = self.service.get_task_by_id(task_id)

            if not task:
                self.display_message(f"No task found with ID {task_id}.")
                return

            print(f"\nSelected task: [{ '✓' if task.completed else '○' }] #{task.id}: {task.title}")
            confirm = self.get_user_input(f"Are you sure you want to delete task #{task_id}? (yes/no): ").strip().lower()

            if confirm in ['yes', 'y', '1']:
                success = self.service.delete_task(task_id)

                if success:
                    self.display_message(f"Task #{task_id} deleted successfully!")
                else:
                    self.display_message(f"Failed to delete task #{task_id}.")
            else:
                self.display_message("Deletion cancelled.")
        except Exception as e:
            self.display_message(f"Unexpected error during deletion: {str(e)}")
        except KeyboardInterrupt:
            self.display_message("\nTask deletion cancelled.")

    def mark_complete_ui(self) -> None:
        """Handle the task completion toggle flow."""
        try:
            print("\n--- Mark Task Complete/Incomplete ---")

            if self.service.get_task_count() == 0:
                self.display_message("No tasks available to mark.")
                return

            self._display_task_list_preview()

            task_id_str = self.get_user_input("Enter task ID to toggle completion: ").strip()
            if not task_id_str.isdigit():
                self.display_message("Invalid task ID. Please enter a number.")
                return

            try:
                task_id = int(task_id_str)
            except ValueError:
                self.display_message("Invalid task ID format. Please enter a valid number.")
                return

            task = self.service.get_task_by_id(task_id)

            if not task:
                self.display_message(f"No task found with ID {task_id}.")
                return

            status_before = "completed" if task.completed else "pending"
            success = self.service.toggle_task_completion(task_id)

            if success:
                status_after = "completed" if task.completed else "pending"
                if status_before == status_after:
                    status_after = "pending" if status_after == "completed" else "completed"

                self.display_message(f"Task #{task_id} marked as {status_after}!")
            else:
                self.display_message(f"Failed to update task #{task_id}.")
        except Exception as e:
            self.display_message(f"Unexpected error during completion toggle: {str(e)}")
        except KeyboardInterrupt:
            self.display_message("\nTask completion toggle cancelled.")

    def get_user_input(self, prompt: str) -> str:
        """
        Safely get user input.

        Args:
            prompt: The prompt to display to the user

        Returns:
            The user's input as a string
        """
        try:
            return input(prompt)
        except EOFError:
            # Handle case where input is not available (e.g., running tests)
            return ""

    def display_message(self, message: str) -> None:
        """
        Display a message to the user.

        Args:
            message: The message to display
        """
        print(f"\n{message}")

    def _display_task_list_preview(self) -> None:
        """Helper method to display a preview of tasks for selection."""
        tasks = self.service.get_tasks()
        if tasks:
            print("\nCurrent tasks:")
            print("-" * 60)
            for task in tasks:
                status = "✓" if task.completed else "○"
                title_preview = task.title[:30] + ".." if len(task.title) > 30 else task.title
                print(f"  #{task.id}: [{status}] {title_preview}")
            print("-" * 60)
        else:
            print("\nNo tasks available.")