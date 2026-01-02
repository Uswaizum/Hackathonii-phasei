# Todo Evolution: Phase I

A clean, modular Python 3.13+ CLI Todo application with in-memory storage.

This project demonstrates Spec-Driven Development (SDD) using an agentic workflow.

## Features

- **Add Tasks**: Title and optional description.
- **View Tasks**: List all tasks with status (ID, Status, Title, Description).
- **Update Tasks**: Edit title or description by ID.
- **Delete Tasks**: Remove tasks by ID.
- **Cycle Status**: Mark tasks as complete or incomplete.

## Requirements

- Python 3.13+
- [uv](https://github.com/astral-sh/uv) (Recommended)

## Getting Started

1. Clone the repository.
2. Run the application:
   ```bash
   uv run src/todo/main.py
   ```

## Usage

Once running, you can use the following commands:
- `add <title> [<description>]`: Add a new task.
- `list`: Show all tasks.
- `done <id>`: Toggle completion status.
- `update <id> <new title> [<new description>]`: Update task details.
- `delete <id>`: Remove a task.
- `help`: Show usage instructions.
- `exit`: Quit the application.

## Development

- **Architecture**: Modular structure (models, storage, cli, main).
- **Testing**: Run tests with `uv run pytest`.
- **Standards**: PEP 8 compliant, type-annotated code.
