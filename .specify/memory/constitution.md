<!--
Sync Impact Report:
- Version change: [INITIAL] → 1.0.0
- List of modified principles:
  - [PRINCIPLE_1_NAME] → I. Agentic Spec-Driven Development (No Manual Coding)
  - [PRINCIPLE_2_NAME] → II. Clean Separation of Concerns (CLI-First)
  - [PRINCIPLE_3_NAME] → III. In-Memory Data Strategy (Phase I)
  - [PRINCIPLE_4_NAME] → IV. Pythonic & Testable Code
  - [PRINCIPLE_5_NAME] → V. Deterministic Behavior & No Global State
- Added sections:
  - Core Quality Standards
  - Output Expectations
- Removed sections: none
- Templates requiring updates (✅ updated / ⚠ pending):
  - ✅ F:\hackathon2-TODO\.specify\templates\plan-template.md
  - ✅ F:\hackathon2-TODO\.specify\templates\spec-template.md
  - ✅ F:\hackathon2-TODO\.specify\templates\tasks-template.md
- Follow-up TODOs: none
-->

# Todo Application Hackathon Constitution

## Core Principles

### I. Agentic Spec-Driven Development (No Manual Coding)
No manual coding is permitted. All code must be generated via Claude Code from approved specifications. All changes must originate from specs, plans, or tasks. Every feature must be traceable to a specification.

### II. Clean Separation of Concerns (CLI-First)
The application must maintain a clean separation between its logic and the user interface. It follows a CLI-first design where all functionality is exposed through a robust command-line interface.

### III. In-Memory Data Strategy (Phase I)
For the current phase, the application will use in-memory data storage only. There should be no persistence to disk or external databases unless the constitution is amended for Phase II.

### IV. Pythonic & Testable Code
Code must adhere to Pythonic standards, being readable and highly testable. Functions should be small and have a clear, singular purpose.

### V. Deterministic Behavior & No Global State
The application must exhibit deterministic behavior under given inputs. Global mutable state is strictly prohibited. Data must be passed explicitly through the system.

## Core Quality Standards

- **Clear Naming**: Use descriptive, intention-revealing names for all variables, functions, and classes.
- **Explicit Data Models**: Define clear structure for all data entities involved in the application.
- **Python 3.13+**: Leverage the latest features of Python 3.13.
- **UV for environment management**: Use UV to manage dependencies and virtual environments.

## Development Workflow

This project follows the Spec-Kit Plus workflow:
1. **Specification**: Define feature requirements in `/specs/<feature>/spec.md`.
2. **Plan**: Design the architecture in `/specs/<feature>/plan.md`.
3. **Tasks**: Break down the implementation into testable tasks in `/specs/<feature>/tasks.md`.
4. **Implementation**: Execute the tasks using agentic tools.

## Output Expectations

The goal is to build a console-based todo application with five core features:
- **Add**: Create a new todo item.
- **Delete**: Remove an existing todo item.
- **Update**: Modify a todo item's description or status.
- **View**: List all todo items.
- **Mark Complete**: Mark a specific todo item as finished.

## Governance

This constitution is the authoritative guide for all development within this repository. Claude Code must strictly follow its principles and standards.

- **Amendment Procedure**: Any changes to these rules require a manual amendment of this file.
- **Versioning Policy**: This document uses semantic versioning.
- **Compliance Review**: All generated artifacts and code must be reviewed against these pillars.

**Version**: 1.0.0 | **Ratified**: 2025-12-31 | **Last Amended**: 2025-12-31
