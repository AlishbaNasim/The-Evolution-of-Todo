---
description: "Task list for todo list console application implementation"
---

# Tasks: Todo List Console Application

**Input**: Design documents from `/specs/1-todo-phase1-console/`
**Prerequisites**: plan.md (required), spec.md (required for user stories), research.md, data-model.md, contracts/

**Tests**: The examples below include test tasks. Tests are OPTIONAL - only include them if explicitly requested in the feature specification.

**Organization**: Tasks are grouped by user story to enable independent implementation and testing of each story.

## Format: `[ID] [P?] [Story] Description`

- **[P]**: Can run in parallel (different files, no dependencies)
- **[Story]**: Which user story this task belongs to (e.g., US1, US2, US3)
- Include exact file paths in descriptions

## Path Conventions

- **Single project**: `src/`, `tests/` at repository root
- **Web app**: `backend/src/`, `frontend/src/`
- **Mobile**: `api/src/`, `ios/src/` or `android/src/`
- Paths shown below assume single project - adjust based on plan.md structure

## Phase 1: Setup (Shared Infrastructure)

**Purpose**: Project initialization and basic structure

- [ ] T001 Create project structure per implementation plan in src/
- [ ] T002 Set up basic Python project structure
- [ ] T003 [P] Configure basic testing setup with pytest

---

## Phase 2: Foundational (Blocking Prerequisites)

**Purpose**: Core infrastructure that MUST be complete before ANY user story can be implemented

**⚠️ CRITICAL**: No user story work can begin until this phase is complete

- [ ] T004 Create Task data model in src/models/task.py
- [ ] T005 Create TaskService with in-memory storage in src/services/task_service.py
- [ ] T006 [P] Set up basic console menu structure in src/cli/menu.py
- [ ] T007 Create main application entry point in src/main.py
- [ ] T008 Implement basic error handling framework

**Checkpoint**: Foundation ready - user story implementation can now begin in parallel

---

## Phase 3: User Story 1 - Add Task (Priority: P1) 🎯 MVP

**Goal**: Enable users to add tasks to their todo list through console interface

**Independent Test**: Can be fully tested by adding a new task through the console menu and verifying it appears in the list

### Tests for User Story 1 (OPTIONAL - only if tests requested) ⚠️

> **NOTE: Write these tests FIRST, ensure they FAIL before implementation**

- [ ] T009 [P] [US1] Unit test for add_task functionality in src/tests/test_task_service.py
- [ ] T010 [P] [US1] Integration test for adding task via console in src/tests/test_console_flow.py

### Implementation for User Story 1

- [ ] T011 [US1] Implement add_task method in src/services/task_service.py
- [ ] T012 [US1] Add input validation for task descriptions in src/services/task_service.py
- [ ] T013 [US1] Create "Add Task" menu option in src/cli/menu.py
- [ ] T014 [US1] Connect "Add Task" menu to service in src/main.py

**Checkpoint**: At this point, User Story 1 should be fully functional and testable independently

---

## Phase 4: User Story 2 - View Task List (Priority: P1)

**Goal**: Enable users to view all their tasks in a numbered list format

**Independent Test**: Can be fully tested by adding multiple tasks and viewing them in the list

### Tests for User Story 2 (OPTIONAL - only if tests requested) ⚠️

- [ ] T015 [P] [US2] Unit test for get_all_tasks functionality in src/tests/test_task_service.py
- [ ] T016 [P] [US2] Integration test for viewing task list via console in src/tests/test_console_flow.py

### Implementation for User Story 2

- [ ] T017 [US2] Implement get_all_tasks method in src/services/task_service.py
- [ ] T018 [US2] Create "View Task List" menu option in src/cli/menu.py
- [ ] T019 [US2] Format task display with IDs and completion status in src/cli/menu.py

**Checkpoint**: At this point, User Stories 1 AND 2 should both work independently

---

## Phase 5: User Story 3 - Mark Task Complete / Incomplete (Priority: P2)

**Goal**: Enable users to mark tasks as complete/incomplete by ID

**Independent Test**: Can be fully tested by marking a task as complete and verifying its status changes

### Tests for User Story 3 (OPTIONAL - only if tests requested) ⚠️

- [ ] T020 [P] [US3] Unit test for update_task_status functionality in src/tests/test_task_service.py
- [ ] T021 [P] [US3] Integration test for marking task complete via console in src/tests/test_console_flow.py

### Implementation for User Story 3

- [ ] T022 [US3] Implement update_task_status method in src/services/task_service.py
- [ ] T023 [US3] Create "Mark Task Complete/Incomplete" menu option in src/cli/menu.py
- [ ] T024 [US3] Add ID validation for task operations in src/services/task_service.py

**Checkpoint**: At this point, User Stories 1, 2 AND 3 should all work independently

---

## Phase 6: User Story 4 - Update Task (Priority: P2)

**Goal**: Enable users to update task descriptions by ID

**Independent Test**: Can be fully tested by updating a task's description and verifying the change persists in memory

### Tests for User Story 4 (OPTIONAL - only if tests requested) ⚠️

- [ ] T025 [P] [US4] Unit test for update_task_description functionality in src/tests/test_task_service.py
- [ ] T026 [P] [US4] Integration test for updating task via console in src/tests/test_console_flow.py

### Implementation for User Story 4

- [ ] T027 [US4] Implement update_task_description method in src/services/task_service.py
- [ ] T028 [US4] Create "Update Task" menu option in src/cli/menu.py
- [ ] T029 [US4] Add validation for updated task descriptions in src/services/task_service.py

**Checkpoint**: At this point, User Stories 1, 2, 3 AND 4 should all work independently

---

## Phase 7: User Story 5 - Delete Task (Priority: P3)

**Goal**: Enable users to delete tasks by ID

**Independent Test**: Can be fully tested by deleting a task and verifying it's removed from the list

### Tests for User Story 5 (OPTIONAL - only if tests requested) ⚠️

- [ ] T030 [P] [US5] Unit test for delete_task functionality in src/tests/test_task_service.py
- [ ] T031 [P] [US5] Integration test for deleting task via console in src/tests/test_console_flow.py

### Implementation for User Story 5

- [ ] T032 [US5] Implement delete_task method in src/services/task_service.py
- [ ] T033 [US5] Create "Delete Task" menu option in src/cli/menu.py
- [ ] T034 [US5] Ensure task IDs remain consistent after deletion in src/services/task_service.py

**Checkpoint**: All user stories should now be independently functional

---

## Phase N: Polish & Cross-Cutting Concerns

**Purpose**: Improvements that affect multiple user stories

- [ ] T035 [P] Documentation updates in docs/
- [ ] T036 Code cleanup and refactoring
- [ ] T037 Error handling improvements across all operations
- [ ] T038 [P] Additional unit tests (if requested) in src/tests/unit/
- [ ] T039 Console UI improvements and user experience enhancements
- [ ] T040 Run quickstart.md validation

---

## Dependencies & Execution Order

### Phase Dependencies

- **Setup (Phase 1)**: No dependencies - can start immediately
- **Foundational (Phase 2)**: Depends on Setup completion - BLOCKS all user stories
- **User Stories (Phase 3+)**: All depend on Foundational phase completion
  - User stories can then proceed in parallel (if staffed)
  - Or sequentially in priority order (P1 → P2 → P3)
- **Polish (Final Phase)**: Depends on all desired user stories being complete

### User Story Dependencies

- **User Story 1 (P1)**: Can start after Foundational (Phase 2) - No dependencies on other stories
- **User Story 2 (P2)**: Can start after Foundational (Phase 2) - May integrate with US1 but should be independently testable
- **User Story 3 (P3)**: Can start after Foundational (Phase 2) - May integrate with US1/US2 but should be independently testable
- **User Story 4 (P4)**: Can start after Foundational (Phase 2) - May integrate with US1/US2/US3 but should be independently testable
- **User Story 5 (P5)**: Can start after Foundational (Phase 2) - May integrate with US1/US2/US3/US4 but should be independently testable

### Within Each User Story

- Tests (if included) MUST be written and FAIL before implementation
- Models before services
- Services before CLI interface
- Core implementation before integration
- Story complete before moving to next priority

### Parallel Opportunities

- All Setup tasks marked [P] can run in parallel
- All Foundational tasks marked [P] can run in parallel (within Phase 2)
- Once Foundational phase completes, all user stories can start in parallel (if team capacity allows)
- All tests for a user story marked [P] can run in parallel
- Different user stories can be worked on in parallel by different team members

---

## Implementation Strategy

### MVP First (User Story 1 Only)

1. Complete Phase 1: Setup
2. Complete Phase 2: Foundational (CRITICAL - blocks all stories)
3. Complete Phase 3: User Story 1
4. **STOP and VALIDATE**: Test User Story 1 independently
5. Deploy/demo if ready

### Incremental Delivery

1. Complete Setup + Foundational → Foundation ready
2. Add User Story 1 → Test independently → Deploy/Demo (MVP!)
3. Add User Story 2 → Test independently → Deploy/Demo
4. Add User Story 3 → Test independently → Deploy/Demo
5. Add User Story 4 → Test independently → Deploy/Demo
6. Add User Story 5 → Test independently → Deploy/Demo
7. Each story adds value without breaking previous stories

### Parallel Team Strategy

With multiple developers:

1. Team completes Setup + Foundational together
2. Once Foundational is done:
   - Developer A: User Story 1
   - Developer B: User Story 2
   - Developer C: User Story 3
   - Developer D: User Story 4
   - Developer E: User Story 5
3. Stories complete and integrate independently

---

## Notes

- [P] tasks = different files, no dependencies
- [Story] label maps task to specific user story for traceability
- Each user story should be independently completable and testable
- Verify tests fail before implementing
- Commit after each task or logical group
- Stop at any checkpoint to validate story independently
- Avoid: vague tasks, same file conflicts, cross-story dependencies that break independence