---
description: "Task list for todo list core functionality implementation"
---

# Tasks: Todo List Core Functionality

**Input**: Design documents from `/specs/1-todo-phase1/`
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

- [ ] T001 Create project structure per implementation plan in backend/
- [ ] T002 Initialize Python project with FastAPI, SQLModel, Neon DB dependencies in backend/
- [ ] T003 [P] Configure linting and formatting tools (black, isort, flake8)

---

## Phase 2: Foundational (Blocking Prerequisites)

**Purpose**: Core infrastructure that MUST be complete before ANY user story can be implemented

**⚠️ CRITICAL**: No user story work can begin until this phase is complete

- [ ] T004 Setup database schema and migrations framework using SQLModel in backend/src/models/
- [ ] T005 [P] Setup API routing and middleware structure in backend/src/api/
- [ ] T006 Create base TodoItem model in backend/src/models/todo_model.py
- [ ] T007 Configure error handling and logging infrastructure in backend/src/
- [ ] T008 Setup environment configuration management in backend/src/config.py
- [ ] T009 Create TodoService in backend/src/services/todo_service.py

**Checkpoint**: Foundation ready - user story implementation can now begin in parallel

---

## Phase 3: User Story 1 - Create New Todo Item (Priority: P1) 🎯 MVP

**Goal**: Enable users to create new todo items with text descriptions

**Independent Test**: Can be fully tested by adding a new todo item through the UI and verifying it appears in the list

### Tests for User Story 1 (OPTIONAL - only if tests requested) ⚠️

> **NOTE: Write these tests FIRST, ensure they FAIL before implementation**

- [ ] T010 [P] [US1] Contract test for POST /todos endpoint in backend/tests/contract/test_todo_contracts.py
- [ ] T011 [P] [US1] Integration test for creating todo item in backend/tests/integration/test_todo_api.py

### Implementation for User Story 1

- [ ] T012 [US1] Create TodoItem model in backend/src/models/todo_model.py
- [ ] T013 [US1] Implement create_todo method in backend/src/services/todo_service.py
- [ ] T014 [US1] Implement POST /todos endpoint in backend/src/api/todo_router.py
- [ ] T015 [US1] Add validation for non-empty descriptions in backend/src/api/todo_router.py
- [ ] T016 [US1] Add logging for todo creation operations

**Checkpoint**: At this point, User Story 1 should be fully functional and testable independently

---

## Phase 4: User Story 2 - View Todo List (Priority: P1)

**Goal**: Enable users to view all their todo items in a list format

**Independent Test**: Can be fully tested by creating multiple todo items and viewing them in the list

### Tests for User Story 2 (OPTIONAL - only if tests requested) ⚠️

- [ ] T017 [P] [US2] Contract test for GET /todos endpoint in backend/tests/contract/test_todo_contracts.py
- [ ] T018 [P] [US2] Integration test for viewing todo list in backend/tests/integration/test_todo_api.py

### Implementation for User Story 2

- [ ] T019 [US2] Implement get_all_todos method in backend/src/services/todo_service.py
- [ ] T020 [US2] Implement GET /todos endpoint in backend/src/api/todo_router.py
- [ ] T021 [US2] Add filtering for completed vs pending items in backend/src/services/todo_service.py

**Checkpoint**: At this point, User Stories 1 AND 2 should both work independently

---

## Phase 5: User Story 3 - Mark Todo as Complete/Incomplete (Priority: P2)

**Goal**: Enable users to mark todo items as complete/incomplete

**Independent Test**: Can be fully tested by marking a todo item as complete and verifying its status changes

### Tests for User Story 3 (OPTIONAL - only if tests requested) ⚠️

- [ ] T022 [P] [US3] Contract test for PUT /todos/{id} endpoint in backend/tests/contract/test_todo_contracts.py
- [ ] T023 [P] [US3] Integration test for updating todo status in backend/tests/integration/test_todo_api.py

### Implementation for User Story 3

- [ ] T024 [US3] Implement update_todo method in backend/src/services/todo_service.py
- [ ] T025 [US3] Implement PUT /todos/{id} endpoint in backend/src/api/todo_router.py
- [ ] T026 [US3] Add validation for todo completion status updates

**Checkpoint**: At this point, User Stories 1, 2 AND 3 should all work independently

---

## Phase 6: User Story 4 - Delete Todo Item (Priority: P2)

**Goal**: Enable users to delete todo items from their list

**Independent Test**: Can be fully tested by deleting a todo item and verifying it's removed from the list

### Tests for User Story 4 (OPTIONAL - only if tests requested) ⚠️

- [ ] T027 [P] [US4] Contract test for DELETE /todos/{id} endpoint in backend/tests/contract/test_todo_contracts.py
- [ ] T028 [P] [US4] Integration test for deleting todo items in backend/tests/integration/test_todo_api.py

### Implementation for User Story 4

- [ ] T029 [US4] Implement delete_todo method in backend/src/services/todo_service.py
- [ ] T030 [US4] Implement DELETE /todos/{id} endpoint in backend/src/api/todo_router.py

**Checkpoint**: All user stories should now be independently functional

---

## Phase 7: User Story 5 - Edit Todo Item (Priority: P3)

**Goal**: Enable users to edit the text description of existing todo items

**Independent Test**: Can be fully tested by editing a todo item's description and verifying the change persists

### Tests for User Story 5 (OPTIONAL - only if tests requested) ⚠️

- [ ] T031 [P] [US5] Contract test for PUT /todos/{id} (update description) endpoint in backend/tests/contract/test_todo_contracts.py
- [ ] T032 [P] [US5] Integration test for editing todo descriptions in backend/tests/integration/test_todo_api.py

### Implementation for User Story 5

- [ ] T033 [US5] Enhance update_todo method in backend/src/services/todo_service.py to support description updates
- [ ] T034 [US5] Enhance PUT /todos/{id} endpoint in backend/src/api/todo_router.py to support description updates

**Checkpoint**: All user stories should now be independently functional

---

## Phase N: Polish & Cross-Cutting Concerns

**Purpose**: Improvements that affect multiple user stories

- [ ] T035 [P] Documentation updates in docs/
- [ ] T036 Code cleanup and refactoring
- [ ] T037 Performance optimization across all stories
- [ ] T038 [P] Additional unit tests (if requested) in backend/tests/unit/
- [ ] T039 Security hardening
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
- Services before endpoints
- Core implementation before integration
- Story complete before moving to next priority

### Parallel Opportunities

- All Setup tasks marked [P] can run in parallel
- All Foundational tasks marked [P] can run in parallel (within Phase 2)
- Once Foundational phase completes, all user stories can start in parallel (if team capacity allows)
- All tests for a user story marked [P] can run in parallel
- Models within a story marked [P] can run in parallel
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