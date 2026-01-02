# Data Model: In-Memory Python Todo Console Application

**Feature**: [001-python-todo-console](spec.md)
**Date**: 2026-01-02
**Status**: Final

## Overview

This document defines the data model for Phase I of the AI-Native To-Do Application. The application uses in-memory storage with a single entity: Task.

## Entities

### Task

Represents a todo item with a unique identifier, title, description, and completion status.

**Attributes**:

| Field      | Type    | Required | Default | Description                              |
|------------|---------|----------|---------|------------------------------------------|
| `id`       | `int`   | Yes      | Auto    | Unique numeric identifier (1, 2, 3, ...) |
| `title`    | `str`   | Yes      | N/A     | Task title (non-empty string)             |
| `description` | `str` | No       | `""`    | Optional task details                     |
| `completed` | `bool` | Yes      | `False` | Completion status (True = complete)       |

**Python Implementation**:
```python
from dataclasses import dataclass

@dataclass
class Task:
    """Represents a todo item."""
    id: int
    title: str
    description: str = ""
    completed: bool = False
```

## Validation Rules

### ID Validation
- **Type**: Positive integer
- **Uniqueness**: Must be unique across all tasks
- **Assignment**: Automatically assigned by TaskManager
- **Reuse**: IDs are never reused after deletion

### Title Validation
- **Required**: Must be provided (non-None)
- **Non-empty**: Cannot be empty string after stripping whitespace
- **Length**: No explicit limit (practical limit for console display)
- **Characters**: Any Unicode characters supported (including emojis)

### Description Validation
- **Optional**: May be None or empty string
- **Default**: Empty string ("") if not provided
- **Length**: No explicit limit
- **Characters**: Any Unicode characters supported

### Completion Status Validation
- **Type**: Boolean (True/False)
- **Default**: False (task starts as incomplete)
- **Transitions**: Can toggle between True and False
- **No Auto-completion**: Status never changes automatically

## State Transitions

```
[Task Created]
      |
      v
Incomplete (completed=False)
      |
      | User Action: Toggle Complete
      v
Complete (completed=True)
      |
      | User Action: Toggle Incomplete
      v
Incomplete (completed=False)
      |
      v
     ... (cycle continues)
```

**Allowed Transitions**:
- `False → True`: Mark task as complete
- `True → False`: Mark task as incomplete

**Prohibited Transitions**:
- No other state changes
- No automatic transitions (always user-initiated)

## Storage Model

### In-Memory Storage Structure

**Primary Storage**: `dict[int, Task]`
- Maps task ID to Task object
- Provides O(1) lookup by ID
- Maintains insertion order (Python 3.7+)

**Display Order**: Iteration over dict values
- Tasks displayed in insertion order
- Deleted tasks removed from sequence
- No sorting or filtering (Phase I)

**ID Generation**: Integer counter
- Initialized to 1 on application start
- Increments after each task addition
- Never decreases (IDs not reused)

### Storage Operations

| Operation | Time Complexity | Description                           |
|-----------|-----------------|---------------------------------------|
| Add Task  | O(1)            | Insert into dict with auto-increment ID |
| Get Task  | O(1)            | Direct lookup by ID in dict            |
| List Tasks | O(n)           | Iterate all values in dict            |
| Update Task | O(1)           | Direct lookup and modify               |
| Delete Task | O(1)           | Remove from dict by key                |
| Toggle Complete | O(1)        | Direct lookup and toggle boolean       |

**Where n = number of tasks in storage**

## Relationships

**No Relationships** (Phase I)
- Tasks are independent entities
- No user/task relationship (single-user application)
- No categories or tags (Phase I scope)
- No dependencies between tasks

## Constraints & Invariants

### Invariants
1. **Unique IDs**: No two tasks share the same ID
2. **Sequential IDs**: New tasks receive IDs in ascending order (1, 2, 3, ...)
3. **Non-empty Titles**: All tasks have non-empty titles
4. **Boolean Completion**: All tasks have either completed=True or completed=False

### Business Rules
1. **ID Immutability**: Task ID never changes after creation
2. **ID Non-reuse**: Deleted task IDs are never reassigned to new tasks
3. **Manual Completion**: Tasks only change status via explicit user action
4. **Session Scope**: All task data exists only for the duration of the application session

## Data Lifecycle

### Creation
```python
task = Task(
    id=1,                          # Auto-assigned by TaskManager
    title="Buy groceries",         # User-provided, validated
    description="Milk, eggs",       # Optional, user-provided
    completed=False                # Default
)
```

### Update
```python
# Update title and/or description
task.title = "New Title"
task.description = "New Description"
# ID remains unchanged
# completed status unchanged (unless explicitly toggled)
```

### Completion Toggle
```python
# Toggle completion status
task.completed = not task.completed
# Other fields unchanged
```

### Deletion
```python
# Remove from storage
del storage[task.id]
# Task object destroyed (garbage collected)
# ID not reused
```

## Example Data

### Empty State
```python
storage = {}
next_id = 1
```

### With Tasks
```python
storage = {
    1: Task(id=1, title="Buy groceries", description="Milk, eggs, bread", completed=False),
    2: Task(id=2, title="Call dentist", description="Schedule checkup", completed=True),
    3: Task(id=3, title="Finish report", description="", completed=False)
}
next_id = 4
```

### After Deletion
```python
# Delete task 2
del storage[2]

storage = {
    1: Task(id=1, title="Buy groceries", description="Milk, eggs, bread", completed=False),
    3: Task(id=3, title="Finish report", description="", completed=False)
}
next_id = 4  # Next task will be ID 4 (not 2)
```

## Migration Notes

**Phase I → Phase II**:
- Task entity will remain largely unchanged
- ID generation may move to database (auto-increment column)
- Storage dict replaced by database queries
- Validation rules remain identical
- State transitions unchanged

**Backward Compatibility**:
- Task entity structure is stable across phases
- Only storage mechanism changes (in-memory → database)
- No breaking changes to Task dataclass definition

## Testing Considerations

### Unit Testing Task Entity
```python
def test_task_creation():
    task = Task(id=1, title="Test", description="Desc", completed=False)
    assert task.id == 1
    assert task.title == "Test"
    assert task.description == "Desc"
    assert task.completed is False

def test_task_defaults():
    task = Task(id=1, title="Test")
    assert task.description == ""
    assert task.completed is False
```

### Integration Testing TaskManager
```python
def test_add_task():
    manager = TaskManager()
    task = manager.add_task("Buy groceries", "Milk, eggs")
    assert task.id == 1
    assert task.title == "Buy groceries"
    assert task.completed is False

def test_unique_ids():
    manager = TaskManager()
    task1 = manager.add_task("First")
    task2 = manager.add_task("Second")
    assert task1.id == 1
    assert task2.id == 2
    assert task1.id != task2.id
```

## References

- **Feature Specification**: [spec.md](spec.md) - User stories and functional requirements
- **Implementation Plan**: [plan.md](plan.md) - Architecture and technical decisions
- **Constitution**: [.specify/memory/constitution.md](../../.specify/memory/constitution.md) - Core principles and Phase I requirements
