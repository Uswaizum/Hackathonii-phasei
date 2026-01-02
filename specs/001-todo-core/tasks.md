# Tasks: Todo Core Application

**Input**: Design documents from `specs/001-todo-core/`
**Prerequisites**: plan.md, spec.md, research.md, data-model.md

**Organization**: Tasks are grouped by user story to enable independent implementation and testing.

## Phase 1: Setup (Shared Infrastructure)

**Purpose**: Project initialization and basic structure

- [x] T001 Create project structure: src/todo, tests/unit, tests/integration
- [x] T002 Initialize Python project with uv (pyproject.toml)
- [x] T003 [P] Configure README.md with project overview
- [x] T004 [P] Configure CLAUDE.md with project specific rules

---

## Phase 2: Foundational (Blocking Prerequisites)

**Purpose**: Core infrastructure required for all user stories

- [x] T005 [P] Implement Task data model in src/todo/models.py
- [x] T006 Implement base InMemoryStore in src/todo/storage.py
- [x] T007 [P] Create base test configuration in tests/conftest.py
- [x] T008 [P] Implement CLI skeleton with help command in src/todo/cli.py

**Checkpoint**: Foundation ready - user story implementation can now begin.

---

## Phase 3: User Story 1 - Create and View Tasks (Priority: P1) 🎯 MVP

**Goal**: User can add tasks and list them to see status.

**Independent Test**: Add a task via CLI and list it; verify it appears with ID 1 and [ ] status.

- [x] T009 [P] [US1] Unit tests for Task creation and Store add_task in tests/unit/test_storage.py
- [x] T010 [US1] Implement store.add_task and store.get_all_tasks in src/todo/storage.py
- [x] T011 [US1] Implement 'add' and 'list' commands in src/todo/cli.py
- [x] T012 [US1] Implement Main entry point with command loop in src/todo/main.py

**Checkpoint**: MVP functional - Task creation and viewing works!

---

## Phase 4: User Story 2 - Task Lifecycle (Priority: P2)

**Goal**: Mark tasks complete/incomplete and delete tasks.

**Independent Test**: Use ID to toggle a task to [x] and then delete it; verify it's gone from list.

- [x] T013 [P] [US2] Unit tests for toggle_task and delete_task in tests/unit/test_storage.py
- [x] T014 [US2] Implement store.delete_task and store.toggle_task in src/todo/storage.py
- [x] T015 [US2] Implement 'done' and 'delete' commands in src/todo/cli.py

---

## Phase 5: User Story 3 - Update Details (Priority: P3)

**Goal**: Update title/description of existing tasks.

**Independent Test**: Change title of task 1 and verify updated title in list.

- [x] T016 [P] [US3] Unit tests for update_task in tests/unit/test_storage.py
- [x] T017 [US3] Implement store.update_task in src/todo/storage.py
- [x] T018 [US3] Implement 'update' command in src/todo/cli.py

---

## Phase 6: Polish & Cross-Cutting Concerns

- [ ] T019 [P] Implement robust error handling for invalid IDs and inputs in src/todo/cli.py
- [x] T020 [P] Final documentation review and usage examples in README.md
- [ ] T021 Run verification against quickstart instructions

---

## Dependencies & Execution Order

### Phase Dependencies
- Phase 1 & 2 must be completed first.
- US1 (Phase 3) is the priority MVP.
- US2 and US3 can proceed in parallel or sequence.

### Implementation Strategy
1. Foundation (Models + Store)
2. MVP (Add/List)
3. Lifecycle (Done/Delete)
4. Flexibility (Update)
5. Polish (Errors/Docs)
