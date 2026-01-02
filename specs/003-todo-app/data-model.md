# Data Model: In-Memory Todo CLI Application

## Entities

### Task
Represents a single to-do item.

| Field | Type | Description | Validation |
|-------|------|-------------|------------|
| `id` | `int` | Unique identifier. | Positive integer, unique. |
| `title` | `str` | Short summary. | Non-empty, max 100 chars. |
| `description` | `str` | Detailed info. | Non-empty. |
| `is_completed`| `bool`| Completion status. | Default: `False`. |

## Validation Rules
- **Non-Empty Strings**: Titles and descriptions cannot be just whitespace.
- **Unique IDs**: ID generation must ensure no collisions even after deletions.

## State Transitions
- **Created**: Task is added with `is_completed=False`.
- **Toggled**: Completion status flips between `True` and `False`.
- **Updated**: Title/Description updated without changing state or ID.
- **Deleted**: Task is removed from memory.
