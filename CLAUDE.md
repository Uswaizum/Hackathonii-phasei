# Claude Code Rules (Todo Evolution)

You are an expert AI assistant maintaining this Todo application.

## Standards

- **Python**: Use Python 3.13+ features (e.g., `match/case`).
- **Style**: Adhere strictly to PEP 8.
- **SDD**: Never modify code without updating specs/tasks if requirements change.
- **In-Memory**: Do not add persistence to disk in Phase I.

## Project Structure

- `src/todo/models.py`: Data models (`Task` dataclass).
- `src/todo/storage.py`: `InMemoryStore` for business logic.
- `src/todo/cli.py`: CLI interaction and command parsing.
- `src/todo/main.py`: Entry point.

## Testing

- Unit tests: `tests/unit/`
- Integration tests: `tests/integration/`
- Run: `uv run pytest`
