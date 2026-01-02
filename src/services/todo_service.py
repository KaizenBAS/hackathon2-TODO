from src.models.task import Task

class TodoService:
    def __init__(self):
        self._tasks: dict[int, Task] = {}
        self._next_id: int = 1

    def _generate_id(self) -> int:
        current_id = self._next_id
        self._next_id += 1
        return current_id

    def add_task(self, title: str, description: str) -> Task:
        task_id = self._generate_id()
        task = Task(id=task_id, title=title, description=description)
        self._tasks[task_id] = task
        return task

    def get_all_tasks(self) -> list[Task]:
        return list(self._tasks.values())

    def delete_task(self, task_id: int) -> bool:
        if task_id in self._tasks:
            del self._tasks[task_id]
            return True
        return False

    def update_task(self, task_id: int, title: str = None, description: str = None) -> bool:
        if task_id not in self._tasks:
            return False

        task = self._tasks[task_id]
        if title is not None:
            task.title = title
        if description is not None:
            task.description = description
        return True

    def toggle_completion(self, task_id: int) -> bool:
        if task_id not in self._tasks:
            return False

        task = self._tasks[task_id]
        task.is_completed = not task.is_completed
        return True
