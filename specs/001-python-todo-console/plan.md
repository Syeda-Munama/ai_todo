# Implementation Plan: In-Memory Python Todo Console Application

**Branch**: `001-python-todo-console` | **Date**: 2026-01-02 | **Spec**: [spec.md](spec.md)
**Input**: Feature specification from `/specs/001-python-todo-console/spec.md`

**Note**: This template is filled in by the `/sp.plan` command. See `.specify/templates/commands/plan.md` for the execution workflow.

## Summary

Build a command-line Todo application demonstrating clean, spec-driven development with clear separation of concerns. The application stores tasks in memory and provides 5 core features: add, view, update, delete, and mark tasks as complete. The architecture follows a three-layer design (Domain, Application, Interface) to maintain independence between business logic and CLI presentation.

## Technical Context

**Language/Version**: Python 3.12+
**Primary Dependencies**: None (standard library only)
**Storage**: In-memory (list or dict)
**Testing**: Manual verification via console interaction (no automated test framework)
**Target Platform**: Command-line interface (CLI), any OS with Python 3.12+
**Project Type**: Single project (console application)
**Performance Goals**: Sub-second response for all operations, support for 1000+ tasks in memory
**Constraints**: Single-process application, no persistence, no external dependencies beyond Python stdlib
**Scale/Scope**: Single-user console session, task list limited only by available memory

## Constitution Check

*GATE: Must pass before Phase 0 research. Re-check after Phase 1 design.*

### I. Correctness First
✅ **PASS** - All 5 core features specified with clear acceptance criteria. Each feature will be implemented exactly as specified before any optimizations.

### II. Incremental Delivery
✅ **PASS** - User stories prioritized (P1: Add/View, P2: Update/Complete, P3: Delete). P1 delivers fully functional MVP. Each story independently testable.

### III. Clarity & Simplicity
✅ **PASS** - Standard library only (no frameworks). Simple data structures (list/dict). Clear naming conventions. Straightforward console I/O.

### IV. Separation of Concerns
✅ **PASS** - Three-layer architecture:
- Domain: Task entity (dataclass)
- Application: TaskManager (business logic)
- Interface: CLI (presentation only)

No layer mixes responsibilities. TaskManager has no CLI dependencies.

### V. AI-Assisted, Human-Controlled
✅ **PASS** - All AI-generated code will be reviewed and documented. No undocumented logic or behaviors. Clear explanations for all design decisions.

### VI. Production Mindset
✅ **PASS** - Proper error handling with clear messages. Input validation at boundaries. Clean architecture from day one. Environment best practices (no hardcoded paths, clear entry point).

### Core Features Compliance
✅ **PASS** - All 5 mandatory features included:
1. Add Task (FR-001, FR-002)
2. View Task List (FR-003)
3. Update Task (FR-004)
4. Delete Task (FR-007)
5. Mark as Complete (FR-006)

### Phase I Requirements Compliance
✅ **PASS** - Meets all Phase I standards:
- ✅ No external databases (in-memory only)
- ✅ CLI-based interaction
- ✅ Modular functions/classes (Task, TaskManager, CLI)
- ✅ Clear input validation and error handling
- ✅ Simple test cases (manual console verification)

**Status**: ✅ **ALL GATES PASSED** - Proceed to Phase 0 research

## Project Structure

### Documentation (this feature)

```text
specs/001-python-todo-console/
├── spec.md              # Feature specification
├── plan.md              # This file (implementation plan)
├── research.md          # Phase 0 output (technical research)
├── data-model.md        # Phase 1 output (Task entity design)
├── quickstart.md        # Phase 1 output (setup/run instructions)
├── contracts/           # Phase 1 output (API contracts - not needed for CLI)
└── tasks.md             # Phase 2 output (implementation tasks - /sp.tasks command)
```

### Source Code (repository root)

```text
src/
├── __init__.py
├── main.py              # Application entry point
├── task.py              # Task entity (dataclass)
├── task_manager.py      # Business logic layer
└── cli.py               # Console interface layer

README.md                # Setup and usage
CLAUDE.md                # Claude Code usage instructions
```

**Structure Decision**: Single project structure (Option 1) is appropriate because:
- This is a console application, not a web or mobile app
- No frontend/backend separation needed
- All code runs in a single Python process
- Standard library only (no framework dependencies)
- Clean separation achieved through modules, not separate repositories

## Complexity Tracking

> **No violations requiring justification**

All constitution principles are satisfied with the planned architecture. The three-layer design provides separation of concerns without introducing unnecessary complexity. Using only the Python standard library aligns with simplicity principles while meeting all functional requirements.

---

## Phase 0: Research & Technical Decisions

### Research Tasks

Based on the Technical Context, the following research areas were identified:

1. **Python CLI Patterns**: Best practices for building command-line interfaces
2. **In-Memory Data Structures**: Choosing between list vs dict for task storage
3. **Input Validation Strategies**: Robust error handling for console input
4. **State Management**: Maintaining sequential IDs and task lookup

### Research Findings

#### 1. Python CLI Patterns

**Decision**: Use a simple menu-driven loop with numbered options

**Rationale**:
- Menu-driven interface is more discoverable than command parsing
- Numbered options map cleanly to functions
- Easier for users to learn (no command syntax to remember)
- Aligns with "Clarity & Simplicity" principle

**Alternatives Considered**:
- Command parsing (e.g., `add`, `list`, `update`): More flexible but requires documentation and help system
- Argument parsing (argparse): Overkill for interactive application

#### 2. In-Memory Data Structures

**Decision**: Use dict for primary storage, with list for display order

**Rationale**:
- Dict provides O(1) lookup by ID (critical for update/delete/toggle operations)
- List maintains insertion order for display
- Simpler than implementing a custom indexed data structure
- Python's dict preserves insertion order (3.7+), but we'll track next_id separately

**Alternatives Considered**:
- List only: O(n) lookup time, requires linear search for updates
- Single dict: Loses insertion order when tasks are deleted
- Database: Violates Phase I constraint (no external storage)

#### 3. Input Validation Strategies

**Decision**: Validate at CLI boundary with clear error messages and retry prompts

**Rationale**:
- Fails fast with user-friendly messages
- Separates validation logic from business logic
- TaskManager operates on validated data only
- Aligns with "Separation of Concerns" principle

**Validation Rules**:
- Task titles: Non-empty, stripped of leading/trailing whitespace
- Task IDs: Must be numeric, must exist in storage
- Menu options: Must be valid menu number or exit command

#### 4. State Management

**Decision**: TaskManager maintains counter for next ID and dict for task storage

**Rationale**:
- Auto-increment counter ensures sequential, gap-free IDs
- Counter initialized to 1, increments after each add
- No ID reuse (deleted IDs are not reassigned)
- Simple and predictable for users

**Alternatives Considered**:
- UUIDs: Overkill for single-user in-memory app, harder to type
- Timestamps: Non-sequential, confusing for users
- User-provided IDs: Error-prone, requires validation

### Architecture Decision Records

#### ADR-001: Three-Layer Architecture

**Context**: Need to separate concerns while keeping implementation simple

**Decision**: Domain (Task) → Application (TaskManager) → Interface (CLI)

**Consequences**:
- **Positive**: TaskManager can be tested independently of CLI
- **Positive**: Easy to swap CLI for GUI in future phases
- **Positive**: Clear boundaries make code easier to understand
- **Negative**: Slightly more boilerplate than monolithic script
- **Neutral**: Acceptable trade-off for improved maintainability

#### ADR-002: Standard Library Only

**Context**: Phase I requirement for minimal dependencies

**Decision**: Use only Python standard library (no third-party packages)

**Consequences**:
- **Positive**: Zero dependency management overhead
- **Positive**: Guaranteed to work on any Python 3.12+ installation
- **Positive**: Forces simple, straightforward solutions
- **Negative**: No fancy formatting libraries (e.g., Rich, Click)
- **Negative**: Manual string formatting for table display
- **Neutral**: Acceptable for Phase I MVP

**Research Complete**: All NEEDS CLARIFICATION items resolved. Proceed to Phase 1.

---

## Phase 1: Design & Contracts

### Data Model

See [data-model.md](data-model.md) for detailed entity definitions.

**Task Entity**:
```python
@dataclass
class Task:
    id: int              # Unique identifier (auto-assigned)
    title: str           # Required, non-empty
    description: str     # Optional, defaults to ""
    completed: bool      # Completion status, defaults to False
```

**Validation Rules**:
- `id`: Must be positive integer, unique across all tasks
- `title`: Must be non-empty string after stripping whitespace
- `description`: Optional string, defaults to empty string
- `completed`: Boolean, defaults to False (incomplete)

**State Transitions**:
- `completed: False → True`: Mark task as complete
- `completed: True → False`: Mark task as incomplete
- No other state transitions (tasks are never auto-completed)

### API Contracts

Note: This is a console application with internal APIs (not REST/GraphQL). The "contracts" below define the interface between CLI and TaskManager.

**TaskManager Public Interface**:

```python
class TaskManager:
    def add_task(self, title: str, description: str = "") -> Task
    def list_tasks(self) -> list[Task]
    def update_task(self, task_id: int, title: str = None, description: str = None) -> Task
    def delete_task(self, task_id: int) -> None
    def toggle_complete(self, task_id: int) -> Task
    def get_task(self, task_id: int) -> Task | None
```

**Error Handling Contract**:
- `ValueError`: Raised for invalid input (empty title, invalid ID)
- Methods return Task objects for successful operations
- `get_task` returns None if task not found (non-throwing lookup)
- Other methods raise ValueError if task_id not found

**Preconditions** (caller must guarantee):
- `add_task`: Title is non-empty string
- `update_task`: task_id exists, at least one of title/description provided
- `delete_task`: task_id exists
- `toggle_complete`: task_id exists

**Postconditions** (guaranteed after successful call):
- `add_task`: Returns Task with unique ID, added to internal storage
- `list_tasks`: Returns all tasks in insertion order
- `update_task`: Task fields updated, other tasks unchanged
- `delete_task`: Task removed from storage, ID not reused
- `toggle_complete`: Task completed status toggled

### CLI Interface Contract

**Main Menu Options**:
```
1. Add Task
2. View Tasks
3. Update Task
4. Mark Complete/Incomplete
5. Delete Task
6. Exit
```

**Input Flow**:
1. Display menu with numbered options
2. Prompt user for choice (1-6)
3. Dispatch to corresponding handler function
4. Handler gathers additional input if needed
5. Call TaskManager method
6. Display result or error message
7. Return to main menu

**Display Format**:
```
Task List:
---------
[✓] 1: Buy groceries
    Milk, eggs, bread

[✗] 2: Call dentist
    Schedule annual checkup

[✓] 3: Finish report
    Q4 financial analysis
```

**Error Messages**:
- Invalid menu choice: "Invalid option. Please enter a number between 1 and 6."
- Empty title: "Task title cannot be empty. Please try again."
- Task not found: "Task {id} not found. Please check the ID and try again."
- Invalid ID format: "Invalid input. Please enter a numeric task ID."

### Quickstart Guide

See [quickstart.md](quickstart.md) for detailed setup and run instructions.

**Quick Start**:
```bash
# Clone repository
cd ai_hackathon2

# Run application
python src/main.py
```

**Requirements**:
- Python 3.12 or higher
- No additional packages needed (standard library only)

**Basic Usage**:
1. Launch application: `python src/main.py`
2. Select option 1 to add a task
3. Enter task title (required) and description (optional)
4. Select option 2 to view all tasks
5. Use options 3-5 to update, complete, or delete tasks
6. Select option 6 to exit

**Known Limitations**:
- Tasks are stored in memory only - all data lost when application exits
- No multi-user support
- No task search or filtering
- No undo functionality
- No task persistence to files or database

---

## Design Artifacts Summary

**Generated Files**:
- ✅ `plan.md` (this file) - Implementation plan with constitution checks
- ✅ `research.md` - Technical research and ADRs (integrated above)
- ✅ `data-model.md` - Task entity definition and validation rules
- ✅ `contracts/` - API contracts between CLI and TaskManager (integrated above)
- ✅ `quickstart.md` - Setup and usage instructions

**Agent Context Update**: Run `.specify/scripts/bash/update-agent-context.sh claude` to update Claude Code context with new technologies (none for this project - stdlib only).

**Constitution Re-Check**: ✅ All gates still passed after Phase 1 design. No violations introduced.

---

## Next Steps

**Proceed to Phase 2**: `/sp.tasks` - Generate actionable implementation tasks

**Input Ready**:
- ✅ Spec: Complete with 4 prioritized user stories
- ✅ Plan: Complete with technical decisions and architecture
- ✅ Data Model: Task entity defined with validation rules
- ✅ Contracts: TaskManager API and CLI interface specified
- ✅ Quickstart: Setup and usage instructions documented

**Task Generation Will**:
- Break down user stories into implementation tasks
- Organize by phase (Setup, Foundational, User Story 1-4)
- Provide file paths and acceptance criteria
- Enable parallel development where possible
