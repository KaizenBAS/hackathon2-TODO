import pytest
from src.services.todo_service import TodoService
from src.models.task import Task

def test_add_task():
    service = TodoService()
    task = service.add_task("Test Title", "Test Description")
    assert task.id == 1
    assert task.title == "Test Title"
    assert task.description == "Test Description"
    assert task.is_completed is False
    assert len(service.get_all_tasks()) == 1

def test_get_all_tasks():
    service = TodoService()
    service.add_task("T1", "D1")
    service.add_task("T2", "D2")
    tasks = service.get_all_tasks()
    assert len(tasks) == 2
    assert tasks[0].id == 1
    assert tasks[1].id == 2

def test_delete_task():
    service = TodoService()
    service.add_task("T1", "D1")
    result = service.delete_task(1)
    assert result is True
    assert len(service.get_all_tasks()) == 0

def test_delete_non_existent_task():
    service = TodoService()
    result = service.delete_task(999)
    assert result is False
