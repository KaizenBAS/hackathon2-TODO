# In-Memory Todo CLI Application (Phase I)

A simple, in-memory Todo CLI application built with Python 3.13 and UV.

## Features
- Add tasks with title and description
- View list of tasks with status indicators
- Update task title and description
- Toggle task completion status
- Delete tasks

## Prerequisites
- Python 3.13+
- [UV](https://github.com/astral-sh/uv) installed

## Installation
```bash
uv sync
```

## Usage

### Help
```bash
python src/main.py --help
```

### Examples

**Add a task:**
```bash
python src/main.py add --title "Buy Milk" --desc "2L semi-skimmed"
```

**View tasks:**
```bash
python src/main.py view
```

**Update a task:**
```bash
python src/main.py update --id 1 --title "Buy Soy Milk"
```

**Toggle completion:**
```bash
python src/main.py toggle --id 1
```

**Delete a task:**
```bash
python src/main.py delete --id 1
```

## Development

### Running Tests
```bash
# Set PYTHONPATH
$env:PYTHONPATH="."  # PowerShell
# or
export PYTHONPATH=. # Bash

# Run tests
pytest
```

---
Phase I: In-Memory Only
🤖 Generated with [Claude Code](https://claude.com)
