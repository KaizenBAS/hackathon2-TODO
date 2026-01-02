import pytest
from src.services.todo_service import TodoService

def test_update_task():
    service = TodoService()
    task = service.add_task("Initial", "D1")
    result = service.update_task(task.id, title="Updated", description="D2")
    assert result is True
    updated_task = service.get_all_tasks()[0]
    assert updated_task.title == "Updated"
    assert updated_task.description == "D2"

def test_update_title_only():
    service = TodoService()
    task = service.add_task("Initial", "D1")
    service.update_task(task.id, title="Updated")
    updated_task = service.get_all_tasks()[0]
    assert updated_task.title == "Updated"
    assert updated_task.description == "D1"

def test_toggle_completion():
    service = TodoService()
    task = service.add_task("T1", "D1")
    assert task.is_completed is False
    result = service.toggle_completion(task.id)
    assert result is True
    assert task.is_completed is True
    service.toggle_completion(task.id)
    assert task.is_completed is False

def test_update_non_existent():
    service = TodoService()
    result = service.update_task(999, title="X")
    assert result is False

def test_toggle_non_existent():
    service = TodoService()
    result = service.toggle_completion(999)
    assert result is False
