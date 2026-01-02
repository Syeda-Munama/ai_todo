# Tasks: In-Memory Python Todo Console Application

**Input**: Design documents from `/specs/001-python-todo-console/`
**Prerequisites**: plan.md ✅, spec.md ✅, data-model.md ✅

**Tests**: Manual verification via console interaction (no automated tests per Phase I requirements)

**Organization**: Tasks are grouped by user story to enable independent implementation and testing of each story.

## Format: `[ID] [P?] [Story] Description`

- **[P]**: Can run in parallel (different files, no dependencies on incomplete tasks)
- **[Story]**: Which user story this task belongs to (e.g., US1, US2, US3)
- Include exact file paths in descriptions

## Path Conventions

- **Single project**: `src/` at repository root
- No tests/ directory (manual verification only)

---

## Phase 1: Setup (Shared Infrastructure)

**Purpose**: Project initialization and basic structure

- [X] T001 Create src/ directory structure with __init__.py, main.py, task.py, task_manager.py, cli.py per implementation plan
- [X] T002 Create src/__init__.py with package docstring describing the todo application

---

## Phase 2: Foundational (Blocking Prerequisites)

**Purpose**: Core infrastructure that MUST be complete before ANY user story can be implemented

**⚠️ CRITICAL**: No user story work can begin until this phase is complete

- [X] T003 [P] Implement Task dataclass in src/task.py with id, title, description, completed fields per data-model.md
- [X] T004 [P] Implement TaskManager class structure in src/task_manager.py with __init__ method initializing storage dict and next_id counter
- [X] T005 Implement TaskManager.add_task method in src/task_manager.py with validation logic (non-empty title check, auto-increment ID assignment)
- [X] T006 Implement TaskManager.list_tasks method in src/task_manager.py returning list of all Task objects in insertion order
- [X] T007 Implement TaskManager.get_task method in src/task_manager.py with ID lookup returning Task or None
- [X] T008 Implement TaskManager.update_task method in src/task_manager.py with title/description updates and ID existence validation
- [X] T009 Implement TaskManager.delete_task method in src/task_manager.py with ID validation and dict removal
- [X] T010 Implement TaskManager.toggle_complete method in src/task_manager.py with boolean toggle logic and ID validation
- [X] T011 Implement CLI class structure in src/cli.py with __init__ method accepting TaskManager instance
- [X] T012 Implement display_menu method in src/cli.py showing 6 numbered options (Add, View, Update, Complete, Delete, Exit)
- [X] T013 Implement get_menu_choice method in src/cli.py with input validation and retry logic for invalid choices
- [X] T014 Implement display_tasks method in src/cli.py formatting task list with [✓]/[✗] indicators, ID, title, and description
- [X] T015 Implement get_task_id method in src/cli.py with numeric input validation and error handling
- [X] T016 Implement get_task_title method in src/cli.py with non-empty validation and whitespace stripping
- [X] T017 Implement get_task_description method in src/cli.py with optional empty input handling

**Checkpoint**: Foundation ready - user story implementation can now begin in parallel

---

## Phase 3: User Story 1 - Add and View Tasks (Priority: P1) 🎯 MVP

**Goal**: Enable users to create new tasks and view all tasks in a list

**Independent Test**: Launch application, add 3 tasks with titles/descriptions, verify they appear in task list with sequential unique IDs and incomplete status indicators

### Implementation for User Story 1

- [X] T018 [US1] Implement handle_add_task method in src/cli.py gathering title and description via get_task_title/get_task_description, calling TaskManager.add_task, displaying success message with assigned ID
- [X] T019 [US1] Implement handle_view_tasks method in src/cli.py calling TaskManager.list_tasks, displaying results via display_tasks, showing empty state message if no tasks
- [X] T020 [US1] Implement add_task_menu method in src/cli.py integrating handle_add_task with "Press Enter to continue" pause
- [X] T021 [US1] Implement view_tasks_menu method in src/cli.py integrating handle_view_tasks with "Press Enter to continue" pause
- [X] T022 [US1] Wire menu options 1 and 2 in CLI main run loop in src/cli.py dispatching to add_task_menu and view_tasks_menu methods
- [X] T023 [US1] Implement handle_exit method in src/cli.py displaying goodbye message and setting running flag to False
- [X] T024 [US1] Wire menu option 6 in CLI main run loop in src/cli.py dispatching to handle_exit method
- [X] T025 [US1] Implement main run loop in src/cli.py with while running cycle calling display_menu, get_menu_choice, and dispatching to handlers
- [X] T026 [US1] Create main entry point in src/main.py instantiating TaskManager and CLI, calling cli.run()

**Checkpoint**: At this point, User Story 1 should be fully functional - users can add tasks and view the task list, delivering a complete minimal todo list

---

## Phase 4: User Story 2 - Update Task Details (Priority: P2)

**Goal**: Enable users to modify title and/or description of existing tasks

**Independent Test**: Create a task, use Update option to modify its title/description, verify only that task changes while others remain unchanged

### Implementation for User Story 2

- [X] T027 [P] [US2] Implement get_updated_title method in src/cli.py prompting for new title with Enter-to-skip support and empty validation
- [X] T028 [P] [US2] Implement get_updated_description method in src/cli.py prompting for new description with Enter-to-skip support
- [X] T029 [US2] Implement handle_update_task method in src/cli.py gathering task ID, new title/description, calling TaskManager.update_task, displaying updated task or error message
- [X] T030 [US2] Implement update_task_menu method in src/cli.py integrating handle_update_task with "Press Enter to continue" pause
- [X] T031 [US2] Wire menu option 3 in CLI main run loop in src/cli.py dispatching to update_task_menu method

**Checkpoint**: At this point, User Stories 1 AND 2 should both work independently - users can add, view, and update tasks

---

## Phase 5: User Story 3 - Mark Tasks as Complete (Priority: P2)

**Goal**: Enable users to toggle task completion status between complete and incomplete

**Independent Test**: Create tasks, use Complete option to toggle their status, verify [✓]/[✗] indicators change accurately in task list

### Implementation for User Story 3

- [X] T032 [US3] Implement handle_toggle_complete method in src/cli.py gathering task ID, calling TaskManager.toggle_complete, displaying success message with new status
- [X] T033 [US3] Implement toggle_complete_menu method in src/cli.py integrating handle_toggle_complete with "Press Enter to continue" pause
- [X] T034 [US3] Wire menu option 4 in CLI main run loop in src/cli.py dispatching to toggle_complete_menu method

**Checkpoint**: At this point, User Stories 1, 2, AND 3 should all work independently - users can add, view, update, and mark tasks complete

---

## Phase 6: User Story 4 - Delete Tasks (Priority: P3)

**Goal**: Enable users to permanently remove tasks from the list

**Independent Test**: Create multiple tasks, delete specific tasks by ID, verify only those tasks are removed and IDs are not reused

### Implementation for User Story 4

- [X] T035 [US4] Implement handle_delete_task method in src/cli.py gathering task ID, calling TaskManager.delete_task, displaying success message
- [X] T036 [US4] Implement delete_task_menu method in src/cli.py integrating handle_delete_task with "Press Enter to continue" pause
- [X] T037 [US4] Wire menu option 5 in CLI main run loop in src/cli.py dispatching to delete_task_menu method

**Checkpoint**: All user stories should now be independently functional - all 5 core features (Add, View, Update, Complete, Delete) work as specified

---

## Phase 7: Polish & Cross-Cutting Concerns

**Purpose**: Improvements that affect multiple user stories and ensure production readiness

- [X] T038 [P] Add comprehensive docstrings to Task dataclass in src/task.py explaining attributes and usage
- [X] T039 [P] Add comprehensive docstrings to all TaskManager methods in src/task_manager.py explaining behavior, parameters, return values, and exceptions
- [X] T040 [P] Add comprehensive docstrings to all CLI methods in src/cli.py explaining user interaction flow
- [X] T041 Add application title and banner display in src/cli.py display_menu method showing "Todo Console Application - Phase I (In-Memory MVP)"
- [X] T042 Enhance error messages in src/cli.py with specific guidance (e.g., "Invalid option. Please enter a number between 1 and 6.", "Task title cannot be empty. Please try again.")
- [X] T043 Add edge case handling in src/task_manager.py for special characters (emojis, unicode) in task titles and descriptions
- [X] T044 Add edge case handling in src/cli.py for non-numeric task ID input with clear "Invalid input. Please enter a numeric task ID." message
- [X] T045 Add empty state handling in src/cli.py display_tasks method showing "No tasks found. Add your first task!" when task list is empty
- [X] T046 Test application with 100+ tasks in src/task_manager.py to verify performance remains sub-second for all operations
- [X] T047 [P] Create README.md in repository root with setup instructions, requirements (Python 3.12+), and usage overview
- [X] T048 [P] Verify quickstart.md in specs/001-python-todo-console/ matches actual application behavior and update if needed
- [X] T049 Run full manual test suite covering all 4 user stories and verify all acceptance scenarios pass
- [X] T050 Verify all 5 core features work correctly per constitution requirements: Add Task, Delete Task, Update Task, View Task List, Mark as Complete

---

## Dependencies & Execution Order

### Phase Dependencies

- **Setup (Phase 1)**: No dependencies - can start immediately
- **Foundational (Phase 2)**: Depends on Setup completion - BLOCKS all user stories
- **User Stories (Phase 3-6)**: All depend on Foundational phase completion
  - User stories can proceed in parallel (if staffed)
  - Or sequentially in priority order (P1 → P2 → P3)
- **Polish (Phase 7)**: Depends on all desired user stories being complete

### User Story Dependencies

- **User Story 1 (P1 - Add/View)**: Can start after Foundational (Phase 2) - No dependencies on other stories
- **User Story 2 (P2 - Update)**: Can start after Foundational (Phase 2) - May integrate with US1 but should be independently testable
- **User Story 3 (P2 - Complete)**: Can start after Foundational (Phase 2) - May integrate with US1/US2 but should be independently testable
- **User Story 4 (P3 - Delete)**: Can start after Foundational (Phase 2) - May integrate with US1/US2/US3 but should be independently testable

### Within Each User Story

- Models before services (completed in Foundational phase)
- Services before endpoints (completed in Foundational phase for TaskManager)
- CLI handlers before menu wiring
- Menu wiring before main loop integration
- Story complete before moving to next priority

### Parallel Opportunities

- **Phase 1**: T001 and T002 can run in sequence (no parallel opportunity - T001 creates files T002 needs)
- **Phase 2**: T003, T004, T011-T017 can run in parallel (different files, no blocking dependencies)
  - Group A: T003 (task.py), T004-T010 (task_manager.py)
  - Group B: T011-T017 (cli.py utility methods)
- **Phase 3**: T027-T028 (US2 helper methods) can run in parallel with each other
- **Phase 7**: T038-T040, T047-T048 can run in parallel (different files/documentation)

---

## Parallel Example: Foundational Phase (Phase 2)

```bash
# Launch all foundational tasks in parallel:
Task: "T003 Implement Task dataclass in src/task.py"
Task: "T004 Implement TaskManager class structure in src/task_manager.py"
Task: "T011 Implement CLI class structure in src/cli.py"
Task: "T012 Implement display_menu method in src/cli.py"
Task: "T013 Implement get_menu_choice method in src/cli.py"
Task: "T014 Implement display_tasks method in src/cli.py"
Task: "T015 Implement get_task_id method in src/cli.py"
Task: "T016 Implement get_task_title method in src/cli.py"
Task: "T017 Implement get_task_description method in src/cli.py"

# After parallel group completes, run sequential tasks:
T005 (depends on T004)
T006 (depends on T004)
T007 (depends on T004)
T008 (depends on T004)
T009 (depends on T004)
T010 (depends on T004)
```

---

## Implementation Strategy

### MVP First (User Story 1 Only)

1. Complete Phase 1: Setup (T001-T002)
2. Complete Phase 2: Foundational (T003-T017) ⚠️ CRITICAL BLOCKER
3. Complete Phase 3: User Story 1 (T018-T026)
4. **STOP and VALIDATE**: Test User Story 1 independently
5. Deploy/demo if ready

**MVP Delivers**:
- Add tasks with title and optional description
- View all tasks in a list with sequential IDs
- Clear visual indication of incomplete status
- Clean exit functionality

**MVP Success Criteria**:
- ✅ Can add 3 tasks and see them in the list
- ✅ Tasks have sequential unique IDs (1, 2, 3)
- ✅ Task list shows ID, title, description, and completion status
- ✅ Application runs without errors
- ✅ User can exit cleanly

### Incremental Delivery

1. Complete Setup + Foundational → Foundation ready
2. Add User Story 1 → Test independently → Deploy/Demo (MVP! ✅)
3. Add User Story 2 → Test independently → Deploy/Demo
4. Add User Story 3 → Test independently → Deploy/Demo
5. Add User Story 4 → Test independently → Deploy/Demo
6. Add Polish → Deploy/Demo (Complete Phase I! 🎉)

Each story adds value without breaking previous stories.

### Parallel Team Strategy

With multiple developers (hypothetical for Phase I):

1. Team completes Setup + Foundational together
2. Once Foundational is done:
   - Developer A: User Story 1 (T018-T026) - 9 tasks
   - Developer B: User Story 2 (T027-T031) - 5 tasks
   - Developer C: User Story 3 (T032-T034) - 3 tasks
   - Developer D: User Story 4 (T035-T037) - 3 tasks
3. Stories complete and integrate independently

---

## Task Summary

**Total Tasks**: 50

**By Phase**:
- Phase 1 (Setup): 2 tasks
- Phase 2 (Foundational): 15 tasks (CRITICAL BLOCKER for all user stories)
- Phase 3 (User Story 1 - P1): 9 tasks
- Phase 4 (User Story 2 - P2): 5 tasks
- Phase 5 (User Story 3 - P2): 3 tasks
- Phase 6 (User Story 4 - P3): 3 tasks
- Phase 7 (Polish): 13 tasks

**By User Story**:
- Setup: 2 tasks
- Foundational: 15 tasks (shared infrastructure)
- User Story 1 (Add/View - P1): 9 tasks
- User Story 2 (Update - P2): 5 tasks
- User Story 3 (Complete - P2): 3 tasks
- User Story 4 (Delete - P3): 3 tasks
- Polish: 13 tasks

**Parallel Opportunities**: 10 tasks marked with [P] can run in parallel
- Phase 2: T003, T004, T011, T012, T013, T014, T015, T016, T017 (9 tasks)
- Phase 4: T027, T028 (2 tasks)
- Phase 7: T038, T039, T040, T047, T048 (5 tasks)

**Independent Test Criteria**:
- **US1 (MVP)**: Add 3 tasks, view list → Verify sequential IDs, titles, descriptions, status indicators visible
- **US2**: Create task, update title/description → Verify only that task changed
- **US3**: Create tasks, toggle completion → Verify [✓]/[✗] indicators update correctly
- **US4**: Create tasks, delete by ID → Verify specific tasks removed, IDs not reused

**Format Validation**: ✅ ALL 50 tasks follow required checklist format:
- Checkbox: `- [ ]`
- Task ID: T001-T050
- [P] marker: Included where applicable
- [Story] label: [US1], [US2], [US3], [US4] for user story tasks (Setup/Foundational/Polish have no story label)
- File path: Every task includes exact file path (src/task.py, src/task_manager.py, src/cli.py, src/main.py, README.md)
