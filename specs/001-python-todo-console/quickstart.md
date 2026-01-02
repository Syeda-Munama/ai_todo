
# Quickstart Guide: In-Memory Python Todo Console Application

**Feature**: [001-python-todo-console](spec.md)
**Phase**: I (In-Memory Console MVP)
**Last Updated**: 2026-01-02

## Overview

This guide will help you quickly set up and run the Phase I Todo Console Application. This is a command-line todo application that demonstrates clean, spec-driven development with clear separation of concerns.

**What this is**:
- A working console todo application with 5 core features
- Demonstrates three-layer architecture (Domain, Application, Interface)
- Uses in-memory storage (data lost on exit)
- Built with Python standard library only

**What this is NOT**:
- Not a web application (see Phase II)
- Not a persistent storage system (data lost on exit)
- Not a multi-user system
- Not an AI-powered application (see Phase III)

## Prerequisites

### Requirements
- **Python**: Version 3.12 or higher
- **Operating System**: Windows, macOS, or Linux
- **Terminal/Console**: Any standard terminal application
- **No additional packages**: Uses Python standard library only

### Check Python Version

```bash
python --version
# or
python3 --version
```

Expected output: `Python 3.12.0` or higher

## Installation

### Step 1: Clone or Download Repository

```bash
# If using git
git clone <repository-url>
cd ai_hackathon2

# Or download and extract the ZIP file
# Then navigate to the project directory
```

### Step 2: Verify Project Structure

Ensure you have the following structure:

```text
ai_hackathon2/
├── src/
│   ├── __init__.py
│   ├── main.py
│   ├── task.py
│   ├── task_manager.py
│   └── cli.py
├── specs/
│   └── 001-python-todo-console/
│       ├── spec.md
│       ├── plan.md
│       ├── data-model.md
│       └── quickstart.md (this file)
├── README.md
└── CLAUDE.md
```

**Note**: If `src/` directory doesn't exist yet, it will be created during implementation (see `/sp.tasks`).

### Step 3: No Dependencies to Install

This application uses only the Python standard library. No `pip install` or `requirements.txt` needed!

**Why no dependencies?**
- Aligns with "Clarity & Simplicity" principle from constitution
- Faster setup (no dependency resolution)
- Guaranteed to work on any Python 3.12+ installation
- Demonstrates that production-quality code doesn't require external packages

## Running the Application

### Start the Application

```bash
python src/main.py
```

**If you see `ModuleNotFoundError`**: The source code hasn't been implemented yet. Run `/sp.tasks` to generate implementation tasks, then complete the implementation.

### Expected Output

Upon successful launch, you should see:

```text
==================================================
Todo Console Application - Phase I (In-Memory MVP)
==================================================

Main Menu:
---------
1. Add Task
2. View Tasks
3. Update Task
4. Mark Complete/Incomplete
5. Delete Task
6. Exit

Enter your choice (1-6):
```

## Basic Usage

### Example Session

```text
Enter your choice (1-6): 1

--- Add Task ---
Enter task title: Buy groceries
Enter task description (optional, press Enter to skip): Milk, eggs, bread

✓ Task added successfully!
Task ID: 1
Title: Buy groceries
Status: Incomplete

Press Enter to continue...
```

```text
Enter your choice (1-6): 1

--- Add Task ---
Enter task title: Call dentist
Enter task description (optional, press Enter to skip):

✓ Task added successfully!
Task ID: 2
Title: Call dentist
Status: Incomplete

Press Enter to continue...
```

```text
Enter your choice (1-6): 2

--- View Tasks ---
Task List:
---------
[✗] 1: Buy groceries
    Milk, eggs, bread

[✗] 2: Call dentist

Total tasks: 2

Press Enter to continue...
```

```text
Enter your choice (1-6): 4

--- Mark Complete/Incomplete ---
Enter task ID: 1

✓ Task status updated!
Task ID: 1 is now: Complete

Press Enter to continue...
```

```text
Enter your choice (1-6): 2

--- View Tasks ---
Task List:
---------
[✓] 1: Buy groceries
    Milk, eggs, bread

[✗] 2: Call dentist

Total tasks: 2

Press Enter to continue...
```

```text
Enter your choice (1-6): 3

--- Update Task ---
Enter task ID: 2
Enter new title (or press Enter to keep current): Schedule dentist appointment
Enter new description (or press Enter to keep current): Annual checkup

✓ Task updated successfully!
Task ID: 2
Title: Schedule dentist appointment
Description: Annual checkup
Status: Incomplete

Press Enter to continue...
```

```text
Enter your choice (1-6): 5

--- Delete Task ---
Enter task ID: 2

✓ Task deleted successfully!

Press Enter to continue...
```

```text
Enter your choice (1-6): 2

--- View Tasks ---
Task List:
---------
[✓] 1: Buy groceries
    Milk, eggs, bread

Total tasks: 1

Press Enter to continue...
```

```text
Enter your choice (1-6): 6

Goodbye! All tasks will be cleared from memory.
```

## Feature Reference

### 1. Add Task
- **Menu Option**: 1
- **Required Input**: Task title (non-empty)
- **Optional Input**: Task description
- **Behavior**: Creates new task with auto-generated ID, sets status to "Incomplete"
- **Validation**: Empty titles are rejected with error message

### 2. View Tasks
- **Menu Option**: 2
- **Input**: None
- **Behavior**: Displays all tasks in insertion order
- **Format**: Shows ID, title, description, and completion status
- **Indicators**: `[✓]` = Complete, `[✗]` = Incomplete
- **Empty State**: Shows "No tasks found. Add your first task!" message

### 3. Update Task
- **Menu Option**: 3
- **Required Input**: Task ID
- **Optional Input**: New title, new description
- **Behavior**: Updates specified fields; unchanged fields remain as-is
- **Validation**: Invalid IDs display "Task not found" error

### 4. Mark Complete/Incomplete
- **Menu Option**: 4
- **Required Input**: Task ID
- **Behavior**: Toggles task completion status (Complete ↔ Incomplete)
- **Validation**: Invalid IDs display "Task not found" error

### 5. Delete Task
- **Menu Option**: 5
- **Required Input**: Task ID
- **Behavior**: Permanently removes task from memory
- **Note**: Deleted task IDs are NOT reused
- **Validation**: Invalid IDs display "Task not found" error

### 6. Exit
- **Menu Option**: 6
- **Input**: None
- **Behavior**: Terminates application, clears all tasks from memory

## Error Handling

### Common Error Messages

| Error Message | Cause | Resolution |
|---------------|-------|------------|
| `Invalid option. Please enter a number between 1 and 6.` | Non-numeric menu choice or number outside range | Enter a number between 1 and 6 |
| `Task title cannot be empty. Please try again.` | Empty title or only whitespace provided | Enter a non-empty title |
| `Task {id} not found. Please check the ID and try again.` | Task ID doesn't exist | Run "View Tasks" to see valid IDs |
| `Invalid input. Please enter a numeric task ID.` | Non-numeric ID entered for update/delete/complete | Enter a numeric ID |

### Edge Cases Handled

- ✅ Empty task list when viewing tasks
- ✅ Special characters in task titles (emojis, unicode)
- ✅ Very long task titles/descriptions (console wrapping)
- ✅ Large number of tasks (1000+ in memory)
- ✅ Whitespace-only input (stripped and validated)

## Troubleshooting

### Application Won't Start

**Problem**: `ModuleNotFoundError: No module named 'src'`

**Solution**: The source code hasn't been implemented yet.
1. Run `/sp.tasks` to generate implementation tasks
2. Complete the implementation tasks
3. Ensure all files exist: `src/main.py`, `src/task.py`, `src/task_manager.py`, `src/cli.py`

**Problem**: `python: command not found`

**Solution**: Python is not installed or not in PATH
1. Install Python 3.12+ from [python.org](https://www.python.org)
2. Add Python to your system PATH
3. Verify installation: `python --version`

### Display Issues

**Problem**: Task list formatting looks broken

**Solution**: Ensure your terminal supports Unicode characters
- Windows: Use Windows Terminal or PowerShell 5.1+
- macOS: Use Terminal.app or iTerm2
- Linux: Use any modern terminal emulator

## Development Setup

### For Development and Testing

If you want to modify or extend the application:

1. **Read the Specification**: [spec.md](spec.md)
2. **Review the Plan**: [plan.md](plan.md)
3. **Understand the Data Model**: [data-model.md](data-model.md)
4. **Generate Implementation Tasks**: Run `/sp.tasks`
5. **Follow Constitution**: [.specify/memory/constitution.md](../../.specify/memory/constitution.md)

### Code Structure

```
src/
├── task.py           # Task entity (dataclass)
├── task_manager.py   # Business logic layer
├── cli.py            # Console interface layer
└── main.py           # Application entry point
```

**Layer Responsibilities**:
- **task.py**: Data structure only (no logic)
- **task_manager.py**: Task operations, validation, state management
- **cli.py**: User interaction, input/output, menu display
- **main.py**: Bootstrap, dependency injection

## Known Limitations

### By Design (Phase I Constraints)

1. **No Persistence**: All tasks lost when application exits
   - **Reason**: Phase I requirement (in-memory only)
   - **Fix**: See Phase II (database persistence)

2. **Single User**: No user accounts or multi-user support
   - **Reason**: Phase I scope (console MVP)
   - **Fix**: See Phase II (user authentication)

3. **No Search/Filter**: Can only view all tasks
   - **Reason**: Phase I scope (core features only)
   - **Fix**: Future enhancement (filter by completion status)

4. **No Undo**: Deleted tasks cannot be recovered
   - **Reason**: Phase I simplicity
   - **Fix**: Future enhancement (confirm before delete)

5. **No Categories/Tags**: All tasks in a single flat list
   - **Reason**: Phase I scope
   - **Fix**: Future enhancement (task categories)

### Platform-Specific Limitations

- **Console Width**: Task display optimized for 80+ character width
- **Unicode Support**: Requires terminal with UTF-8 encoding
- **Keyboard Input**: No mouse support (keyboard-only interface)

## Next Steps

### After Phase I Implementation

1. **Test All Features**: Verify all 5 core features work correctly
2. **Review Code**: Ensure clean, readable, well-structured code
3. **Check Compliance**: Verify constitution principles followed
4. **Document Learnings**: Note any improvements for Phase II

### Moving to Phase II

Phase II will add:
- **Web Interface**: Next.js frontend + FastAPI backend
- **Database Persistence**: PostgreSQL with SQLModel
- **REST API**: Endpoints for all task operations
- **User Authentication**: Login/logout functionality

See constitution for Phase II requirements: [.specify/memory/constitution.md](../../.specify/memory/constitution.md)

## Support

### Documentation

- **Feature Specification**: [spec.md](spec.md) - Detailed requirements and user stories
- **Implementation Plan**: [plan.md](plan.md) - Architecture and technical decisions
- **Data Model**: [data-model.md](data-model.md) - Entity definitions and validation rules
- **Constitution**: [.specify/memory/constitution.md](../../.specify/memory/constitution.md) - Project principles and phase requirements

### Getting Help

If you encounter issues not covered in this guide:

1. Check the error message (see Error Handling section)
2. Review the troubleshooting steps above
3. Consult the feature specification for expected behavior
4. Verify your Python version (3.12+ required)

## Summary

**You're ready to use Phase I Todo Console Application when:**
- ✅ Python 3.12+ is installed
- ✅ Source code is implemented (run `/sp.tasks` if not)
- ✅ You understand the menu-driven interface
- ✅ You know the 5 core features (Add, View, Update, Complete, Delete)

**Quick Command**:
```bash
python src/main.py
```

Enjoy managing your tasks! 📝
