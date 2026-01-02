"""TaskManager: Business logic layer for task operations."""

from typing import Optional


class TaskManager:
    """Manages task storage and operations.

    Provides methods for creating, reading, updating, and deleting tasks.
    All tasks are stored in-memory using a dictionary keyed by task ID.

    Attributes:
        _tasks: Dictionary mapping task IDs to Task objects
        _next_id: Counter for assigning unique sequential IDs

    Example:
        >>> manager = TaskManager()
        >>> task = manager.add_task("Buy groceries", "Milk, eggs")
        >>> task.id
        1
        >>> all_tasks = manager.list_tasks()
        >>> len(all_tasks)
        1
    """

    def __init__(self) -> None:
        """Initialize an empty task manager."""
        self._tasks: dict[int, "Task"] = {}
        self._next_id: int = 1

    def add_task(self, title: str, description: str = "") -> "Task":
        """Add a new task to storage.

        Args:
            title: Task title (must be non-empty)
            description: Optional task description

        Returns:
            The created Task object with auto-assigned ID

        Raises:
            ValueError: If title is empty after stripping whitespace

        Example:
            >>> manager = TaskManager()
            >>> task = manager.add_task("Call dentist", "Schedule checkup")
            >>> task.id
            1
        """
        if not title or not title.strip():
            raise ValueError("Task title cannot be empty")

        task_id = self._next_id
        self._next_id += 1

        from task import Task

        task = Task(
            id=task_id,
            title=title.strip(),
            description=description.strip() if description else "",
            completed=False
        )

        self._tasks[task_id] = task
        return task

    def list_tasks(self) -> list["Task"]:
        """Get all tasks in insertion order.

        Returns:
            List of all Task objects in order of creation

        Example:
            >>> manager = TaskManager()
            >>> manager.add_task("First task")
            >>> manager.add_task("Second task")
            >>> tasks = manager.list_tasks()
            >>> len(tasks)
            2
        """
        return list(self._tasks.values())

    def get_task(self, task_id: int) -> Optional["Task"]:
        """Retrieve a task by ID.

        Args:
            task_id: Unique identifier of the task

        Returns:
            Task object if found, None otherwise

        Example:
            >>> manager = TaskManager()
            >>> task = manager.add_task("Test task")
            >>> found = manager.get_task(1)
            >>> found.title
            'Test task'
            >>> not_found = manager.get_task(999)
            >>> not_found is None
            True
        """
        return self._tasks.get(task_id)

    def update_task(
        self,
        task_id: int,
        title: Optional[str] = None,
        description: Optional[str] = None
    ) -> "Task":
        """Update a task's title and/or description.

        Args:
            task_id: Unique identifier of the task to update
            title: New title (if provided, must be non-empty)
            description: New description (optional)

        Returns:
            The updated Task object

        Raises:
            ValueError: If task_id not found or title is empty

        Example:
            >>> manager = TaskManager()
            >>> task = manager.add_task("Old title")
            >>> updated = manager.update_task(1, title="New title")
            >>> updated.title
            'New title'
        """
        task = self.get_task(task_id)
        if task is None:
            raise ValueError(f"Task {task_id} not found")

        if title is not None:
            if not title or not title.strip():
                raise ValueError("Task title cannot be empty")
            task.title = title.strip()

        if description is not None:
            task.description = description.strip() if description else ""

        return task

    def delete_task(self, task_id: int) -> None:
        """Delete a task from storage.

        Args:
            task_id: Unique identifier of the task to delete

        Raises:
            ValueError: If task_id not found

        Note:
            Deleted task IDs are not reused. The next new task
            will receive the next sequential ID.

        Example:
            >>> manager = TaskManager()
            >>> task = manager.add_task("To be deleted")
            >>> manager.delete_task(1)
            >>> manager.get_task(1) is None
            True
        """
        if task_id not in self._tasks:
            raise ValueError(f"Task {task_id} not found")

        del self._tasks[task_id]

    def toggle_complete(self, task_id: int) -> "Task":
        """Toggle a task's completion status.

        Flips the completed boolean from False to True or vice versa.

        Args:
            task_id: Unique identifier of the task to toggle

        Returns:
            The updated Task object with toggled status

        Raises:
            ValueError: If task_id not found

        Example:
            >>> manager = TaskManager()
            >>> task = manager.add_task("Test task")
            >>> task.completed
            False
            >>> updated = manager.toggle_complete(1)
            >>> updated.completed
            True
        """
        task = self.get_task(task_id)
        if task is None:
            raise ValueError(f"Task {task_id} not found")

        task.completed = not task.completed
        return task
