"""Main entry point for the Todo Console Application."""

import sys


def main() -> None:
    """Main function to start the application.

    Instantiates TaskManager and CLI, then starts the interactive loop.
    """
    from task_manager import TaskManager
    from cli import CLI

    print("Initializing Todo Console Application...")

    manager = TaskManager()
    cli = CLI(manager)

    cli.run()


if __name__ == "__main__":
    main()
