# Quickstart: Todo In-Memory App

## Running the App
1. Ensure you have Python 3.13+ installed.
2. Run using `uv run src/todo/main.py` or `python src/todo/main.py`.

## Running Tests
1. Install pytest: `pip install pytest`
2. Run tests: `pytest`

## Manual Verification Flow
1. Start the app.
2. `add Coffee Buy some beans` -> Should show "Added task 1".
3. `list` -> Should show task 1 with status `[ ]`.
4. `done 1` -> Should show "Task 1 marked as complete".
5. `list` -> Should show task 1 with status `[x]`.
6. `update 1 Beans "Get heavy roast"` -> Should show "Task 1 updated".
7. `delete 1` -> Should show "Task 1 deleted".
8. `exit` -> Should quit gracefully.
