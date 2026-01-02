"""CLI: Console interface layer for user interaction."""

import sys
from typing import Optional


class CLI:
    """Command-line interface for the todo application.

    Manages user interaction through a menu-driven console interface.
    Delegates business logic operations to TaskManager.

    Attributes:
        _manager: TaskManager instance for task operations
        _running: Boolean flag controlling main loop

    Example:
        >>> manager = TaskManager()
        >>> cli = CLI(manager)
        >>> cli.run()  # Starts interactive menu loop
    """

    def __init__(self, manager: "TaskManager") -> None:
        """Initialize CLI with a TaskManager instance.

        Args:
            manager: TaskManager instance for business logic operations
        """
        from task_manager import TaskManager

        if not isinstance(manager, TaskManager):
            raise TypeError("manager must be a TaskManager instance")

        self._manager = manager
        self._running = False

    def display_menu(self) -> None:
        """Display the main menu with all available options.

        Shows a numbered list of actions the user can perform.
        """
        print("\n" + "=" * 50)
        print("Todo Console Application - Phase I (In-Memory MVP)")
        print("=" * 50)
        print("\nMain Menu:")
        print("1. Add Task")
        print("2. View Tasks")
        print("3. Update Task")
        print("4. Mark Complete/Incomplete")
        print("5. Delete Task")
        print("6. Exit")

    def get_menu_choice(self) -> int:
        """Prompt user for menu selection and validate input.

        Returns:
            Integer between 1 and 6 representing user's choice

        Note:
            Loops until valid input is provided.
        """
        while True:
            try:
                choice = input("\nEnter your choice (1-6): ").strip()
                choice_num = int(choice)

                if 1 <= choice_num <= 6:
                    return choice_num
                else:
                    print("Invalid option. Please enter a number between 1 and 6.")
            except ValueError:
                print("Invalid input. Please enter a numeric task ID.")

    def display_tasks(self, tasks: list["Task"]) -> None:
        """Display a list of tasks in a formatted table.

        Args:
            tasks: List of Task objects to display

        Example:
            >>> manager = TaskManager()
            >>> manager.add_task("Buy groceries", "Milk, eggs")
            >>> cli = CLI(manager)
            >>> cli.display_tasks(manager.list_tasks())
        """
        if not tasks:
            print("\nNo tasks found. Add your first task!")
            return

        print("\nTask List:")
        print("-" * 50)

        for task in tasks:
            status = "[✓]" if task.completed else "[✗]"
            print(f"{status} {task.id}: {task.title}")

            if task.description:
                print(f"    {task.description}")

        print("-" * 50)

    def get_task_id(self) -> int:
        """Prompt user for a task ID and validate input.

        Returns:
            Valid task ID as integer

        Note:
            Loops until valid numeric input is provided.
        """
        while True:
            try:
                task_id_str = input("Enter task ID: ").strip()
                return int(task_id_str)
            except ValueError:
                print("Invalid input. Please enter a numeric task ID.")

    def get_task_title(self) -> str:
        """Prompt user for task title and validate non-empty.

        Returns:
            Non-empty task title string

        Note:
            Loops until non-empty input is provided.
        """
        while True:
            title = input("Enter task title: ").strip()
            if title:
                return title
            print("Task title cannot be empty. Please try again.")

    def get_task_description(self) -> str:
        """Prompt user for optional task description.

        Returns:
            Description string (may be empty)

        Note:
            Empty input is allowed and treated as no description.
        """
        description = input("Enter task description (optional, press Enter to skip): ").strip()
        return description

    def get_updated_title(self) -> Optional[str]:
        """Prompt user for updated task title.

        Returns:
            New title string, or None if user skips

        Note:
            User can press Enter to skip (no change to title).
            If provided, title must be non-empty.
        """
        new_title = input("Enter new title (press Enter to skip): ").strip()

        if not new_title:
            return None

        return new_title

    def get_updated_description(self) -> Optional[str]:
        """Prompt user for updated task description.

        Returns:
            New description string, or None if user skips

        Note:
            User can press Enter to skip (no change to description).
        """
        new_desc = input("Enter new description (press Enter to skip): ").strip()

        if new_desc == "":
            return None

        return new_desc

    def handle_add_task(self) -> None:
        """Handle the add task workflow.

        Prompts user for title and description, creates task via TaskManager,
        and displays success message with assigned ID.
        """
        print("\n--- Add New Task ---")

        title = self.get_task_title()
        description = self.get_task_description()

        try:
            task = self._manager.add_task(title, description)
            print(f"\n✓ Task added successfully with ID: {task.id}")
        except ValueError as e:
            print(f"\n✗ Error: {e}")

    def handle_view_tasks(self) -> None:
        """Handle the view tasks workflow.

        Retrieves all tasks from TaskManager and displays them.
        Shows empty state message if no tasks exist.
        """
        print("\n--- View All Tasks ---")

        tasks = self._manager.list_tasks()
        self.display_tasks(tasks)

    def handle_update_task(self) -> None:
        """Handle the update task workflow.

        Prompts for task ID and new title/description, updates task,
        and displays result or error message.
        """
        print("\n--- Update Task ---")

        try:
            task_id = self.get_task_id()

            # Check if task exists before prompting for updates
            if not self._manager.get_task(task_id):
                print(f"\n✗ Error: Task {task_id} not found. Please check the ID and try again.")
                return

            new_title = self.get_updated_title()
            new_description = self.get_updated_description()

            if new_title is None and new_description is None:
                print("\nNo changes made (both fields skipped).")
                return

            updated_task = self._manager.update_task(task_id, new_title, new_description)

            print(f"\n✓ Task {updated_task.id} updated successfully:")
            print(f"  Title: {updated_task.title}")
            if updated_task.description:
                print(f"  Description: {updated_task.description}")

        except ValueError as e:
            print(f"\n✗ Error: {e}")

    def handle_toggle_complete(self) -> None:
        """Handle the toggle complete workflow.

        Prompts for task ID, toggles completion status, and displays result.
        """
        print("\n--- Mark Complete/Incomplete ---")

        try:
            task_id = self.get_task_id()

            updated_task = self._manager.toggle_complete(task_id)
            status = "complete" if updated_task.completed else "incomplete"

            print(f"\n✓ Task {updated_task.id} marked as {status}")

        except ValueError as e:
            print(f"\n✗ Error: {e}")

    def handle_delete_task(self) -> None:
        """Handle the delete task workflow.

        Prompts for task ID, deletes task, and displays success message.
        """
        print("\n--- Delete Task ---")

        try:
            task_id = self.get_task_id()

            # Show task details before deletion
            task = self._manager.get_task(task_id)
            if task is None:
                print(f"\n✗ Error: Task {task_id} not found. Please check the ID and try again.")
                return

            print(f"\nDeleting task: {task.id}: {task.title}")

            self._manager.delete_task(task_id)
            print(f"\n✓ Task {task_id} deleted successfully")

        except ValueError as e:
            print(f"\n✗ Error: {e}")

    def handle_exit(self) -> None:
        """Handle the exit workflow.

        Displays goodbye message and sets running flag to False,
        causing the main loop to terminate.
        """
        print("\n" + "=" * 50)
        print("Thank you for using Todo Console Application!")
        print("All tasks are stored in-memory only and will be lost.")
        print("=" * 50)
        self._running = False

    def add_task_menu(self) -> None:
        """Add task menu option with pause before returning.

        Wraps handle_add_task with a pause for user to read output.
        """
        self.handle_add_task()
        input("\nPress Enter to continue...")

    def view_tasks_menu(self) -> None:
        """View tasks menu option with pause before returning.

        Wraps handle_view_tasks with a pause for user to read output.
        """
        self.handle_view_tasks()
        input("\nPress Enter to continue...")

    def update_task_menu(self) -> None:
        """Update task menu option with pause before returning.

        Wraps handle_update_task with a pause for user to read output.
        """
        self.handle_update_task()
        input("\nPress Enter to continue...")

    def toggle_complete_menu(self) -> None:
        """Toggle complete menu option with pause before returning.

        Wraps handle_toggle_complete with a pause for user to read output.
        """
        self.handle_toggle_complete()
        input("\nPress Enter to continue...")

    def delete_task_menu(self) -> None:
        """Delete task menu option with pause before returning.

        Wraps handle_delete_task with a pause for user to read output.
        """
        self.handle_delete_task()
        input("\nPress Enter to continue...")

    def run(self) -> None:
        """Main application loop.

        Displays menu, accepts user input, dispatches to handlers,
        and continues until user selects exit option.

        Menu Options:
            1: Add Task
            2: View Tasks
            3: Update Task
            4: Mark Complete/Incomplete
            5: Delete Task
            6: Exit
        """
        self._running = True

        while self._running:
            try:
                self.display_menu()
                choice = self.get_menu_choice()

                if choice == 1:
                    self.add_task_menu()
                elif choice == 2:
                    self.view_tasks_menu()
                elif choice == 3:
                    self.update_task_menu()
                elif choice == 4:
                    self.toggle_complete_menu()
                elif choice == 5:
                    self.delete_task_menu()
                elif choice == 6:
                    self.handle_exit()

            except KeyboardInterrupt:
                print("\n\nInterrupt detected. Exiting gracefully...")
                self.handle_exit()
            except Exception as e:
                print(f"\n✗ Unexpected error: {e}")
                print("Continuing...")
                input("\nPress Enter to continue...")
