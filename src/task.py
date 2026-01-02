"""Task entity representing a todo item."""

from dataclasses import dataclass


@dataclass
class Task:
    """Represents a todo item.

    Attributes:
        id: Unique numeric identifier (auto-assigned by TaskManager)
        title: Task title (required, non-empty string)
        description: Optional task details (defaults to empty string)
        completed: Completion status (True = complete, False = incomplete)

    Example:
        >>> task = Task(id=1, title="Buy groceries", description="Milk, eggs", completed=False)
        >>> task.id
        1
        >>> task.title
        'Buy groceries'
    """

    id: int
    title: str
    description: str = ""
    completed: bool = False
