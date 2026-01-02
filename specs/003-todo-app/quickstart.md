# Quickstart: In-Memory Todo CLI Application

## Prerequisites
- Python 3.13+
- UV installed

## Installation
```bash
uv sync
```

## Running the App
```bash
python src/main.py --help
```

## Examples

### Add a Task
```bash
python src/main.py add --title "Buy Milk" --desc "2L of semi-skimmed"
```

### View Tasks
```bash
python src/main.py view
```

### Toggle Completion
```bash
python src/main.py toggle --id 1
```

### Delete a Task
```bash
python src/main.py delete --id 1
```
