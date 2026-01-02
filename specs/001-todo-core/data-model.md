# Data Model: Todo Application

## Task Entity

### Attributes
| Field | Type | Required | Description |
|-------|------|----------|-------------|
| id | int | Yes | Unique auto-incrementing identifier |
| title | str | Yes | Short summary of the task |
| description | str | No | Detailed explanation (defaults to empty string) |
| is_completed | bool | Yes | Completion status (defaults to False) |

### Validation Rules
- `title` must be a non-empty string.
- `id` must be greater than 0.

## InMemoryStore Entity

### State
- `tasks`: Dictionary[int, Task]
- `next_id`: int (starts at 1)

### Transitions
- `add_task(title, description)` -> Returns created Task
- `get_all_tasks()` -> Returns List[Task]
- `update_task(id, title=None, description=None)` -> Returns updated Task or None
- `delete_task(id)` -> Returns bool (success)
- `toggle_task(id)` -> Returns updated Task or None
