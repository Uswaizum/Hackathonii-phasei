import sys
from todo.storage import InMemoryStore
from todo.cli import TodoCLI

def main():
    """Main entry point for the Todo application."""
    store = InMemoryStore()
    cli = TodoCLI(store)
    cli.run()

if __name__ == "__main__":
    main()
