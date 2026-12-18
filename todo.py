#!/usr/bin/env python3
"""
CLI Todo App - A simple command-line task manager.
"""
import argparse
import json
import sys
from pathlib import Path
from datetime import datetime
from typing import List, Dict, Optional

TODO_FILE = Path.home() / ".todo.json"


def load_todos() -> List[Dict]:
    """Load todos from JSON file."""
    if TODO_FILE.exists():
        try:
            with open(TODO_FILE, "r") as f:
                return json.load(f)
        except json.JSONDecodeError:
            return []
    return []


def save_todos(todos: List[Dict]) -> None:
    """Save todos to JSON file."""
    with open(TODO_FILE, "w") as f:
        json.dump(todos, f, indent=2)


def add_todo(text: str) -> None:
    """Add a new todo."""
    todos = load_todos()
    todo = {
        "id": len(todos) + 1,
        "text": text,
        "done": False,
        "created_at": datetime.now().isoformat(),
    }
    todos.append(todo)
    save_todos(todos)
    print(f"Added: {text}")


def list_todos(show_all: bool = False) -> None:
    """List all todos."""
    todos = load_todos()
    if not todos:
        print("No tasks yet. Add one with: todo add \"your task\"")
        return

    for todo in todos:
        if not show_all and todo["done"]:
            continue
        status = "x" if todo["done"] else " "
        print(f"  [{status}] {todo['id']}: {todo['text']}")


def complete_todo(todo_id: int) -> None:
    """Mark a todo as done."""
    todos = load_todos()
    for todo in todos:
        if todo["id"] == todo_id:
            todo["done"] = True
            save_todos(todos)
            print(f"Completed: {todo['text']}")
            return
    print(f"Task {todo_id} not found")


def delete_todo(todo_id: int) -> None:
    """Delete a todo."""
    todos = load_todos()
    for i, todo in enumerate(todos):
        if todo["id"] == todo_id:
            text = todo["text"]
            todos.pop(i)
            # Re-index IDs
            for j, t in enumerate(todos):
                t["id"] = j + 1
            save_todos(todos)
            print(f"Deleted: {text}")
            return
    print(f"Task {todo_id} not found")


def clear_completed() -> None:
    """Remove all completed todos."""
    todos = load_todos()
    completed = [t for t in todos if t["done"]]
    if not completed:
        print("No completed tasks to clear")
        return
    todos = [t for t in todos if not t["done"]]
    for j, t in enumerate(todos):
        t["id"] = j + 1
    save_todos(todos)
    print(f"Cleared {len(completed)} completed task(s)")


def main() -> None:
    parser = argparse.ArgumentParser(
        prog="todo",
        description="Simple CLI todo manager",
        formatter_class=argparse.RawDescriptionHelpFormatter,
        epilog="""
Examples:
  todo add "Buy groceries"
  todo list
  todo list --all
  todo done 1
  todo rm 2
  todo clear
        """,
    )
    subparsers = parser.add_subparsers(dest="command", required=True)

    # Add
    add_parser = subparsers.add_parser("add", help="Add a new task")
    add_parser.add_argument("text", help="Task description")

    # List
    list_parser = subparsers.add_parser("list", help="List tasks")
    list_parser.add_argument(
        "-a", "--all", action="store_true", help="Show completed tasks too"
    )

    # Done
    done_parser = subparsers.add_parser("done", help="Mark task as complete")
    done_parser.add_argument("id", type=int, help="Task ID")

    # Remove
    rm_parser = subparsers.add_parser("rm", help="Remove a task")
    rm_parser.add_argument("id", type=int, help="Task ID")

    # Clear
    subparsers.add_parser("clear", help="Remove all completed tasks")

    args = parser.parse_args()

    if args.command == "add":
        add_todo(args.text)
    elif args.command == "list":
        list_todos(show_all=args.all)
    elif args.command == "done":
        complete_todo(args.id)
    elif args.command == "rm":
        delete_todo(args.id)
    elif args.command == "clear":
        clear_completed()


if __name__ == "__main__":
    main()