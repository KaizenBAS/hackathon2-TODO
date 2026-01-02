from src.services.todo_service import TodoService

def add_command(service: TodoService, args):
    task = service.add_task(args.title, args.desc)
    print(f"Added task: {task.title} (ID: {task.id})")

def view_command(service: TodoService, args):
    tasks = service.get_all_tasks()
    if not tasks:
        print("No tasks found")
        return

    print(f"{'ID':<4} {'Title':<20} {'Status':<10}")
    print("-" * 35)
    for task in tasks:
        status = "[X]" if task.is_completed else "[ ]"
        print(f"{task.id:<4} {task.title:<20} {status:<10}")

def delete_command(service: TodoService, args):
    if service.delete_task(args.id):
        print(f"Deleted task {args.id}")
    else:
        print(f"Error: Task with ID {args.id} not found")

def update_command(service: TodoService, args):
    if service.update_task(args.id, title=args.title, description=args.desc):
        print(f"Updated task {args.id}")
    else:
        print(f"Error: Task with ID {args.id} not found")

def toggle_command(service: TodoService, args):
    if service.toggle_completion(args.id):
        print(f"Toggled task {args.id}")
    else:
        print(f"Error: Task with ID {args.id} not found")
