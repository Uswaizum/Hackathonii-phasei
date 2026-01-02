# Research: Todo Core Implementation

## Decision: Data Structure for Storage
- **Selected**: Python `dict` mapping `int` IDs to `Task` objects.
- **Rationale**: Provides O(1) lookup, update, and deletion by ID. Simpler to manage than a list when IDs are the primary handle.
- **Alternatives considered**: `list` (requires O(N) lookup/index management), `dataclasses` (used for the Task model itself).

## Decision: CLI Command Parsing
- **Selected**: Custom command loop with simple string splitting and `match/case` statement.
- **Rationale**: Since no external libraries are allowed (no `click` or `argparse` complex setups), a standard `input()` loop with `match` provides the cleanest Python 3.13+ syntax.
- **Alternatives considered**: `cmd` module (a bit boilerplate-heavy for this scope), `argparse` (better for one-off commands than an interactive loop).

## Decision: Task Identity
- **Selected**: Basic integer counter in `InMemoryStore`.
- **Rationale**: Requirements specify "auto-incremented IDs".
- **Alternatives considered**: UUIDs (more complex and harder for user to type in CLI).
