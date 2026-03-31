import pytest
from pawpal_system import Owner, Pet, Task, Scheduler

def test_task_completion():
    task = Task("Walk", "08:00", 30, "high")
    assert not task.is_complete
    task.mark_complete()
    assert task.is_complete

def test_add_task_to_pet():
    pet = Pet("Mochi", "dog")
    task = Task("Food", "08:00", 10, "high")
    pet.add_task(task)
    assert len(pet.tasks) == 1
    assert pet.tasks[0].description == "Food"

def test_scheduler_sorting():
    tasks = [
        Task("Lunch", "12:00", 20, "medium"),
        Task("Breakfast", "08:00", 20, "high"),
        Task("Dinner", "18:00", 20, "low")
    ]
    sorted_tasks = Scheduler.sort_by_time(tasks)
    assert sorted_tasks[0].description == "Breakfast"
    assert sorted_tasks[1].description == "Lunch"
    assert sorted_tasks[2].description == "Dinner"

def test_conflict_detection():
    tasks = [
        Task("Walk", "08:00", 30, "high"),
        Task("Breakfast", "08:15", 15, "high")
    ]
    conflicts = Scheduler.check_conflicts(tasks)
    assert len(conflicts) == 1
    assert "Conflict between 'Walk' and 'Breakfast'" in conflicts[0]

def test_no_conflict():
    tasks = [
        Task("Walk", "08:00", 30, "high"),
        Task("Rest", "08:30", 30, "low")
    ]
    conflicts = Scheduler.check_conflicts(tasks)
    assert len(conflicts) == 0

def test_recurrence():
    task = Task("Feeding", "07:30", 10, "high", is_complete=True, is_daily=True)
    pet = Pet("Mochi", "dog", [task])
    Scheduler.generate_recurring_tasks(pet)
    assert len(pet.tasks) == 2
    assert pet.tasks[1].description == "Feeding (Next Day)"
    assert not pet.tasks[1].is_complete

def test_empty_schedule():
    tasks = []
    assert Scheduler.sort_by_time(tasks) == []
    assert Scheduler.check_conflicts(tasks) == []

def test_midnight_task():
    tasks = [
        Task("Midnight Snack", "23:55", 10, "low"),
        Task("Early Morning", "00:05", 10, "medium")
    ]
    # Note: current sort handles this by string comparison "00:05" comes before "23:55"
    sorted_tasks = Scheduler.sort_by_time(tasks)
    assert sorted_tasks[0].description == "Early Morning"
    assert sorted_tasks[1].description == "Midnight Snack"

def test_filtering():
    tasks = [
        Task("Walk", "08:00", 30, "high", is_complete=True),
        Task("Breakfast", "09:00", 15, "medium", is_complete=False)
    ]
    completed = Scheduler.filter_tasks(tasks, is_complete=True)
    pending = Scheduler.filter_tasks(tasks, is_complete=False)
    assert len(completed) == 1
    assert completed[0].description == "Walk"
    assert len(pending) == 1
    assert pending[0].description == "Breakfast"
