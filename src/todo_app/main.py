#!/usr/bin/env python3
"""
Main entry point for the Todo Console App.

This module provides the main function that initializes and runs the application.
"""

from todo_app.services import TodoService
from todo_app.ui import TodoCLI


def create_app():
    """
    Create and configure the application components.

    Returns:
        TodoCLI: The configured CLI application instance
    """
    service = TodoService()
    cli = TodoCLI(service)
    return cli


def main():
    """
    Main entry point for the application.

    Creates the application and runs it.
    """
    try:
        app = create_app()
        app.run()
    except KeyboardInterrupt:
        print("\n\nApplication interrupted by user. Goodbye!")
    except Exception as e:
        print(f"\nAn unexpected error occurred: {e}")
        print("Please try again or contact support if the issue persists.")
        import traceback
        traceback.print_exc()  # Print full traceback for debugging


if __name__ == "__main__":
    main()