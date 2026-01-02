# Research: In-Memory Todo CLI Application

## Overview
This document consolidates research and architectural decisions for Phase I of the Todo CLI app.

## Key Decisions

### Decision: Python 3.13+ with UV
- **Decision**: Use Python 3.13 and UV for environment management.
- **Rationale**: Python 3.13 is the specified requirement in the constitution. UV provides fast, deterministic dependency management.
- **Alternatives Considered**: Standard pip/venv (too slow/manual), Older Python versions (rejected per constitution).

### Decision: In-Memory Storage Pattern
- **Decision**: Use a dictionary-based storage service.
- **Rationale**: Dictionary provides O(1) lookup by task ID, simplifying Add, Update, and Delete operations.
- **Alternatives Considered**: List of objects (O(n) lookup), External libraries (rejected per Phase I scope).

### Decision: CLI Library
- **Decision**: Use `argparse` from the standard library.
- **Rationale**: Keeps dependencies to zero as per the "minimize engineering" principle while providing robust command parsing.
- **Alternatives Considered**: Click/Typer (over-engineering for Phase I).

### Decision: Task ID Generation
- **Decision**: Simple incrementing counter.
- **Rationale**: Guaranteed uniqueness within a session and deterministic behavior.
- **Alternatives Considered**: UUIDs (more complex than needed for a session-based app).

## Best Practices
- **Small Functions**: Each CLI command maps to a single service method.
- **Explicit Models**: Use `dataclasses` for the Task model to ensure type hints and clarity.
- **Test-First**: Use `pytest` to write unit tests for the service layer before implementation.
