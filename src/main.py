import argparse
import sys
import os
import shlex

# Add project root to sys.path to allow relative imports from src
sys.path.insert(0, os.path.abspath(os.path.join(os.path.dirname(__file__), "..")))

from src.services.todo_service import TodoService
from src.cli.commands import add_command, view_command, delete_command, update_command, toggle_command

def create_parser():
    parser = argparse.ArgumentParser(description="In-Memory Todo CLI Application", prog="")
    subparsers = parser.add_subparsers(dest="command", help="Available commands")

    # Add command
    add_parser = subparsers.add_parser("add", help="Add a new task")
    add_parser.add_argument("--title", required=True, help="Task title")
    add_parser.add_argument("--desc", required=True, help="Task description")

    # View command
    subparsers.add_parser("view", help="View all tasks")

    # Delete command
    delete_parser = subparsers.add_parser("delete", help="Delete a task")
    delete_parser.add_argument("--id", type=int, required=True, help="Task ID")

    # Update command
    update_parser = subparsers.add_parser("update", help="Update a task")
    update_parser.add_argument("--id", type=int, required=True, help="Task ID")
    update_parser.add_argument("--title", help="New task title")
    update_parser.add_argument("--desc", help="New task description")

    # Toggle command
    toggle_parser = subparsers.add_parser("toggle", help="Toggle task completion")
    toggle_parser.add_argument("--id", type=int, required=True, help="Task ID")

    # Exit command
    subparsers.add_parser("exit", help="Exit the application")

    return parser

def main():
    service = TodoService()
    parser = create_parser()

    print("--- In-Memory Todo CLI (Interactive Mode) ---")
    print("Type 'help' for commands or 'exit' to quit.")

    while True:
        try:
            user_input = input("\ntodo> ").strip()
            if not user_input:
                continue

            # Handle help manually for better UX in loop
            if user_input.lower() in ["help", "--help", "-h"]:
                parser.print_help()
                continue

            # shlex splits the string correctly even with quotes
            try:
                args_list = shlex.split(user_input)
            except ValueError as e:
                print(f"Error parsing input: {e}")
                continue

            try:
                # Use parse_known_args to avoid exiting on error
                args, unknown = parser.parse_known_args(args_list)
            except SystemExit:
                continue

            if args.command == "exit":
                print("Goodbye!")
                break

            if args.command == "add":
                add_command(service, args)
            elif args.command == "view":
                view_command(service, args)
            elif args.command == "delete":
                delete_command(service, args)
            elif args.command == "update":
                update_command(service, args)
            elif args.command == "toggle":
                toggle_command(service, args)
            elif args.command is None:
                print(f"Unknown command. Available: add, view, delete, update, toggle, exit")

        except EOFError:
            print("\nGoodbye!")
            break
        except Exception as e:
            print(f"An error occurred: {e}")

if __name__ == "__main__":
    main()
