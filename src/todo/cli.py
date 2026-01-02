import sys
from typing import List
from .storage import InMemoryStore

class TodoCLI:
    """Handles CLI interaction and command parsing."""

    def __init__(self, store: InMemoryStore):
        self.store = store

    def show_help(self):
        """Displays available commands."""
        print("\nAvailable Commands:")
        print("  add <title> [<description>]  - Add a new task")
        print("  list                         - Show all tasks")
        print("  done <id>                    - Toggle completion status")
        print("  update <id> <title> [<desc>] - Update task details")
        print("  delete <id>                  - Delete a task")
        print("  help                         - Show this help message")
        print("  exit                         - Quit the application")

    def run(self):
        """Starts the CLI loop."""
        print("Todo Evolution CLI v0.1.0")
        print("Type 'help' for commands.")

        while True:
            try:
                line = input("\ntodo> ").strip()
                if not line:
                    continue

                parts = line.split(maxsplit=2)
                command = parts[0].lower()
                args = parts[1:]

                match command:
                    case "exit":
                        break
                    case "help":
                        self.show_help()
                    case "add":
                        if not args:
                            print("Error: Missing title for task.")
                        else:
                            # If second split (args[1]) exists, it's the title + desc
                            # but parts[1:] is already title and the rest
                            title = args[0]
                            desc = args[1] if len(args) > 1 else ""
                            task = self.store.add_task(title, desc)
                            print(f"Added task {task.id}: {task.title}")
                    case "list":
                        tasks = self.store.get_all_tasks()
                        if not tasks:
                            print("No tasks found.")
                        else:
                            print("\nYour Todo List:")
                            for t in tasks:
                                status = "[x]" if t.is_completed else "[ ]"
                                print(f"{t.id}. {status} {t.title} - {t.description}")
                    case "done":
                        if not args:
                            print("Error: Missing task ID.")
                        else:
                            try:
                                t_id = int(args[0])
                                task = self.store.toggle_task(t_id)
                                if task:
                                    status = "complete" if task.is_completed else "incomplete"
                                    print(f"Task {t_id} marked as {status}.")
                                else:
                                    print(f"Error: Task {t_id} not found.")
                            except ValueError:
                                print("Error: ID must be a number.")
                    case "delete":
                        if not args:
                            print("Error: Missing task ID.")
                        else:
                            try:
                                t_id = int(args[0])
                                if self.store.delete_task(t_id):
                                    print(f"Task {t_id} deleted.")
                                else:
                                    print(f"Error: Task {t_id} not found.")
                            except ValueError:
                                print("Error: ID must be a number.")
                    case "update":
                        if len(args) < 2:
                            print("Error: Missing ID or Title.")
                        else:
                            try:
                                t_id = int(args[0])
                                # split args[1] (which is title + remainder)
                                remaining = args[1].split(maxsplit=1)
                                title = remaining[0]
                                desc = remaining[1] if len(remaining) > 1 else None

                                task = self.store.update_task(t_id, title=title, description=desc)
                                if task:
                                    print(f"Task {t_id} updated.")
                                else:
                                    print(f"Error: Task {t_id} not found.")
                            except ValueError:
                                print("Error: ID must be a number.")
                    case _:
                        print(f"Unknown command: {command}. Type 'help' for usage.")
            except (EOFError, KeyboardInterrupt):
                break
        print("\nGoodbye!")
