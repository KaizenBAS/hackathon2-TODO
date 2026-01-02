# Tasks: In-Memory Todo CLI Application (Phase I)

**Input**: Design documents from `/specs/003-todo-app/`
**Prerequisites**: phase1.todo.plan.md (required), phase1.todo.spec.md (required), research.md, data-model.md

**Tests**: Using pytest for unit and integration testing.

**Organization**: Tasks are grouped by user story to enable independent implementation and testing.

## Format: `[ID] [P?] [Story] Description`

- **[P]**: Can run in parallel (different files, no dependencies)
- **[Story]**: Which user story this task belongs to (e.g., US1, US2)
- Include exact file paths in descriptions

## Path Conventions

- **Single project**: `src/`, `tests/` at repository root

## Phase 1: Setup (Shared Infrastructure)

**Purpose**: Project initialization and basic structure

- [ ] T001 Create project structure: src/models, src/services, src/cli, tests/unit, tests/integration
- [ ] T002 Initialize Python 3.13 project with UV and pytest dependencies
- [ ] T003 [P] Configure pytest in pyproject.toml

---

## Phase 2: Foundational (Blocking Prerequisites)

**Purpose**: Core infrastructure that MUST be complete before ANY user story can be implemented

**⚠️ CRITICAL**: No user story work can begin until this phase is complete

- [ ] T004 Create Task model dataclass in src/models/task.py
- [ ] T005 Implement base TodoService class with in-memory dictionary in src/services/todo_service.py
- [ ] T006 Implement deterministic ID generation logic in src/services/todo_service.py
- [ ] T007 Setup main entry point with argparse skeleton in src/main.py

**Checkpoint**: Foundation ready - user story implementation can now begin in parallel

---

## Phase 3: User Story 1 - Maintain Task Lifecycle (Priority: P1) 🎯 MVP

**Goal**: Implement Add, View, and Delete core loop

**Independent Test**: Add task -> View list -> Delete task -> View list (empty)

### Tests for User Story 1
> **NOTE: Write these tests FIRST, ensure they FAIL before implementation**

- [ ] T008 [P] [US1] Unit tests for add_task, get_all_tasks, delete_task in tests/unit/test_lifecycle.py
- [ ] T009 [P] [US1] Integration tests for CLI add, view, delete commands in tests/integration/test_cli_lifecycle.py

### Implementation for User Story 1

- [ ] T010 [US1] Implement add_task, get_all_tasks, delete_task in src/services/todo_service.py
- [ ] T011 [US1] Implement add, view, delete CLI commands in src/cli/commands.py
- [ ] T012 [US1] Hook CLI commands into argparse in src/main.py
- [ ] T013 [US1] Add error handling for non-existent IDs in delete command

**Checkpoint**: At this point, User Story 1 should be fully functional and testable independently

---

## Phase 4: User Story 2 - Task Updates and Completion (Priority: P2)

**Goal**: Implement Update and Toggle Completion

**Independent Test**: Add task -> Update title -> Toggle completion -> View status indicator

### Tests for User Story 2

- [ ] T014 [P] [US2] Unit tests for update_task and toggle_completion in tests/unit/test_updates.py
- [ ] T015 [P] [US2] Integration tests for CLI update and toggle commands in tests/integration/test_cli_updates.py

### Implementation for User Story 2

- [ ] T016 [US2] Implement update_task and toggle_completion in src/services/todo_service.py
- [ ] T017 [US2] Implement update and toggle CLI commands in src/cli/commands.py
- [ ] T018 [US2] Hook update/toggle commands into argparse in src/main.py
- [ ] T019 [US2] Implement visual indicator ("[X]" / "[ ]") in view command output

**Checkpoint**: At this point, User Stories 1 AND 2 should both work independently

---

## Phase 5: Polish & Cross-Cutting Concerns

**Purpose**: Improvements that affect multiple user stories

- [ ] T020 [P] Finalize README.md based on quickstart.md
- [ ] T021 Code cleanup and PEP 8 formatting check
- [ ] T022 [P] Verify SC-002 (performance) with basic timing tests
- [ ] T023 Run full test suite (unit + integration)

---

## Dependencies & Execution Order

### Phase Dependencies

- **Setup (Phase 1)**: No dependencies
- **Foundational (Phase 2)**: Depends on Phase 1
- **User Stories (Phase 3+)**: Depend on Phase 2 completion
- **Polish (Final Phase)**: Depends on US1 and US2 being complete

---

## Implementation Strategy

### MVP First (User Story 1 Only)

1. Complete Phase 1 & 2
2. Complete Phase 3 (Add/View/Delete)
3. **STOP and VALIDATE**: Verify life cycle works via CLI
4. Proceed to Phase 4
