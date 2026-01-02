# Todo Console Application - Phase I (In-Memory MVP)

A simple command-line todo application demonstrating clean architecture with separation of concerns between domain logic, business logic, and user interface.

## Features

- **Add Task**: Create tasks with a title (required) and optional description
- **View Tasks**: Display all tasks with completion status indicators
- **Update Task**: Modify task title and/or description
- **Mark Complete/Incomplete**: Toggle task completion status
- **Delete Task**: Remove tasks from the list

## Requirements

- Python 3.10 or higher (3.12+ recommended)
- No external dependencies (standard library only)

## Installation

1. Clone the repository:
```bash
cd ai_hackathon2
```

2. Verify Python version:
```bash
python3 --version
```

## Usage

Run the application:
```bash
python3 src/main.py
```

### Interactive Menu

Once started, you'll see a menu with 6 options:

```
1. Add Task           - Create a new task
2. View Tasks         - See all tasks in the list
3. Update Task        - Modify title/description of existing task
4. Mark Complete      - Toggle task completion status
5. Delete Task        - Remove a task from the list
6. Exit              - Quit the application
```

### Example Workflow

1. Select option 1 to add tasks:
   - Enter a title (required, non-empty)
   - Enter a description (optional, press Enter to skip)

2. Select option 2 to view all tasks:
   - Tasks are displayed with sequential IDs
   - [✓] indicates complete tasks
   - [✗] indicates incomplete tasks

3. Select option 3 to update a task:
   - Enter the task ID
   - Enter new title (press Enter to skip)
   - Enter new description (press Enter to skip)

4. Select option 4 to toggle completion:
   - Enter the task ID
   - Status toggles between complete and incomplete

5. Select option 5 to delete a task:
   - Enter the task ID
   - Task is permanently removed

6. Select option 6 to exit:
   - All data is stored in-memory only and will be lost

## Architecture

The application follows a three-layer architecture:

### Domain Layer (`src/task.py`)
- **Task**: Dataclass representing a todo item
  - `id`: Unique numeric identifier (auto-assigned)
  - `title`: Task title (required, non-empty)
  - `description`: Optional task details
  - `completed`: Boolean completion status

### Application Layer (`src/task_manager.py`)
- **TaskManager**: Business logic for task operations
  - `add_task()`: Create new task with auto-increment ID
  - `list_tasks()`: Retrieve all tasks in insertion order
  - `get_task()`: Lookup task by ID
  - `update_task()`: Modify task title/description
  - `delete_task()`: Remove task from storage
  - `toggle_complete()`: Toggle completion status

### Interface Layer (`src/cli.py`)
- **CLI**: Console-based user interface
  - Menu-driven interaction with numbered options
  - Input validation and error handling
  - Formatted task display with status indicators

## Known Limitations

- **No Persistence**: All tasks are stored in-memory only
  - Data is lost when the application exits
  - No way to save/load tasks from files

- **Single Session**: Each run starts with an empty task list
  - No multi-user support
  - No data sharing between sessions

- **No Search/Filter**: Can only view all tasks
  - No search by title or description
  - No filtering by completion status

- **No Undo**: Deleted tasks cannot be recovered
  - IDs are never reused
  - No undo/redo functionality

## Development

### Project Structure
```
src/
├── __init__.py          # Package initialization
├── main.py              # Application entry point
├── task.py              # Task dataclass (domain layer)
├── task_manager.py      # Business logic (application layer)
└── cli.py               # Console interface (presentation layer)
```

### Design Principles

1. **Separation of Concerns**: Each layer has distinct responsibilities
2. **Single Responsibility**: Functions do one thing well
3. **Input Validation**: All user input validated at CLI boundary
4. **Clear Error Messages**: User-friendly error feedback
5. **Type Hints**: Full type annotations for readability
6. **Docstrings**: Comprehensive documentation for all public APIs

## Testing

Manual testing checklist:

1. **Add Task**: Create 3 tasks, verify sequential IDs (1, 2, 3)
2. **View Tasks**: Verify all tasks display with correct status indicators
3. **Update Task**: Modify title/description of task 2, verify change
4. **Mark Complete**: Toggle task 1 to complete, verify [✓] indicator
5. **Delete Task**: Delete task 3, verify it's removed and ID not reused
6. **Edge Cases**:
   - Empty task title (should reject)
   - Invalid task ID (should show error)
   - Non-numeric input (should show error)
   - Special characters in title/description (should accept)

## Future Enhancements (Phase II+)

- File-based persistence (JSON, CSV, SQLite)
- Task search and filtering
- Task categories and tags
- Due dates and priorities
- Multi-user support
- Web-based interface
- Undo/redo functionality
- Import/export capabilities

## License

This is a demonstration project for the AI Hackathon 2.

## Contributing

This project follows Spec-Driven Development (SDD) principles. See `.specify/` directory for specifications, implementation plans, and tasks.
