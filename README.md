# CLI Todo App

[![Python](https://img.shields.io/badge/Python-3.8%2B-blue)](https://python.org)
[![License](https://img.shields.io/badge/License-MIT-green)](LICENSE)
[![Tests](https://img.shields.io/badge/Tests-passing-brightgreen)]()

A simple, fast command-line task manager written in Python. No dependencies, stores data locally in JSON.

## Features

- ✅ Add, list, complete, remove tasks
- 📝 Persistent storage (`~/.todo.json`)
- 🎯 Zero dependencies — pure Python stdlib
- 📦 Installable via pip (`pip install -e .`)
- 🖥️ Cross-platform (Windows, macOS, Linux)
- 📖 Clean help with examples (`todo --help`)

## Installation

### From Source (Recommended)
```bash
git clone https://github.com/Somtoszn/Todo-List
cd Todo-List
pip install -e .
```

### Quick Test (No Install)
```bash
git clone https://github.com/Somtoszn/Todo-List
cd Todo-List
python todo.py --help
```

### Requirements
- Python 3.8+

## Usage

```bash
# Add a task
todo add "Buy groceries"

# List pending tasks (default)
todo list

# List all tasks including completed
todo list --all
todo list -a

# Mark task as complete
todo done 1

# Remove a task permanently
todo rm 2

# Clear all completed tasks
todo clear
```

### Command Reference

| Command | Alias | Description | Example |
|---------|-------|-------------|---------|
| `add` | `a` | Add a new task | `todo add "Buy milk"` |
| `list` | `ls` | List pending tasks | `todo list` |
| `list -a` | `ls -a` | List all tasks | `todo list -a` |
| `done` | `d` | Mark complete | `todo done 1` |
| `rm` | `remove` | Delete task | `todo rm 2` |
| `clear` | `c` | Clear completed | `todo clear` |

## Data Storage

Tasks are stored in **`~/.todo.json`** (your home directory):

```json
[
  {
    "id": 1,
    "text": "Learn Python",
    "done": false,
    "created_at": "2024-01-15T10:30:00.123456"
  },
  {
    "id": 2,
    "text": "Build a CLI app",
    "done": true,
    "created_at": "2024-01-15T11:00:00.789012"
  }
]
```

- **Persists across reboots/sessions**
- **Human-readable JSON** — easy to backup or migrate
- **Auto-created** on first use

## Development

### Setup
```bash
git clone https://github.com/Somtoszn/Todo-List
cd Todo-List
pip install -e ".[dev]"
```

### Run Tests
```bash
pytest
```

### Format Code
```bash
black todo.py
ruff check todo.py
```

### Project Structure
```
Todo-List/
├── todo.py          # Main CLI application
├── pyproject.toml   # Package config (build, deps, scripts)
├── README.md        # This file
├── LICENSE          # MIT License
└── .gitignore       # Git ignore rules
```

## Adding Features

Ideas for expansion:
- **Due dates** — `--due "2024-12-31"` flag on add
- **Categories/Tags** — `#work`, `#personal` parsing
- **Priority levels** — `!1` high, `!2` medium, `!3` low
- **Search/Filter** — `todo list --tag work`
- **Export** — `todo export > backup.json`
- **Colors** — `rich` library for pretty output

## Contributing

1. Fork the repo
2. Create a feature branch (`git checkout -b feature/amazing`)
3. Commit changes (`git commit -m 'Add amazing feature'`)
4. Push to branch (`git push origin feature/amazing`)
5. Open a Pull Request

## License

MIT License — see [LICENSE](LICENSE) for details.

## Author

**Somtoszn** — [GitHub](https://github.com/Somtoszn)

---

*Built as a learning project. Feedback welcome!*