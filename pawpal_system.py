from dataclasses import dataclass, field
from typing import List, Optional
from datetime import datetime, timedelta

@dataclass
class Task:
    """Represents a single pet care task."""
    description: str
    time: str  # Format: "HH:MM"
    duration_minutes: int
    priority: str  # "high", "medium", "low"
    is_complete: bool = False
    is_daily: bool = False

    def mark_complete(self):
        """Changes the task's status to complete."""
        self.is_complete = True

@dataclass
class Pet:
    """Represents a pet and its associated tasks."""
    name: str
    species: str
    tasks: List[Task] = field(default_factory=list)

    def add_task(self, task: Task):
        """Appends a new task to the pet's list."""
        self.tasks.append(task)

@dataclass
class Owner:
    """Represents the pet owner and their pets."""
    name: str
    pets: List[Pet] = field(default_factory=list)

    def add_pet(self, pet: Pet):
        """Registers a new pet under the owner's management."""
        self.pets.append(pet)

    def get_all_tasks(self) -> List[Task]:
        """Retrieves an aggregated list of all tasks from all pets."""
        all_tasks = []
        for pet in self.pets:
            all_tasks.extend(pet.tasks)
        return all_tasks

class Scheduler:
    """Logic engine for managing pet care schedules."""
    
    @staticmethod
    def sort_by_time(tasks: List[Task]) -> List[Task]:
        """Orders tasks chronologically using a lambda time key."""
        return sorted(tasks, key=lambda x: datetime.strptime(x.time, "%H:%M"))

    @staticmethod
    def check_conflicts(tasks: List[Task]) -> List[str]:
        """Identifies overlapping tasks for the same pet and returns warning messages."""
        sorted_tasks = Scheduler.sort_by_time(tasks)
        conflicts = []
        
        for i in range(len(sorted_tasks) - 1):
            t1 = sorted_tasks[i]
            t2 = sorted_tasks[i+1]
            
            # Simplified overlap check
            t1_start = datetime.strptime(t1.time, "%H:%M")
            t1_end = t1_start + timedelta(minutes=t1.duration_minutes)
            t2_start = datetime.strptime(t2.time, "%H:%M")
            
            if t2_start < t1_end:
                conflicts.append(f"Conflict between '{t1.description}' and '{t2.description}' at {t2.time}.")
        
        return conflicts

    @staticmethod
    def generate_recurring_tasks(pet: Pet):
        """Creates next-day instances for completed daily tasks."""
        new_tasks = []
        for task in pet.tasks:
            if task.is_daily and task.is_complete:
                new_tasks.append(Task(
                    description=f"{task.description} (Next Day)",
                    time=task.time,
                    duration_minutes=task.duration_minutes,
                    priority=task.priority,
                    is_complete=False,
                    is_daily=True
                ))
        for t in new_tasks:
            pet.add_task(t)

    @staticmethod
    def filter_tasks(tasks: List[Task], is_complete: Optional[bool] = None) -> List[Task]:
        """Filters tasks by their completion status."""
        if is_complete is None:
            return tasks
        return [t for t in tasks if t.is_complete == is_complete]
