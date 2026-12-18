# CLI Todo App

A simple command-line task manager written in Python.

## Installation

```bash
# Clone and install
git clone https://github.com/Somtoszn/python-todo-cli
cd python-todo-cli
pip install -e .
```

## Usage

```bash
# Add a task
todo add "Buy groceries"

# List pending tasks
todo list

# List all tasks (including completed)
todo list --all

# Mark task as complete
todo done 1

# Remove a task
todo rm 2

# Clear all completed tasks
todo clear
```

## Data Storage

Tasks are stored in `~/.todo.json` — persists across sessions.

## Commands

| Command | Description |
|---------|-------------|
| `todo add "text"` | Add a new task |
| `todo list` | List pending tasks |
| `todo list -a` | List all tasks |
| `todo done <id>` | Mark task complete |
| `todo rm <id>` | Delete a task |
| `todo clear` | Remove completed tasks |