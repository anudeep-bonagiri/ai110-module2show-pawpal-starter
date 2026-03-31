# PawPal+ (Module 2 Project)

You are building **PawPal+**, a Streamlit app that helps a pet owner plan care tasks for their pet.

## Scenario

A busy pet owner needs help staying consistent with pet care. They want an assistant that can:

- Track pet care tasks (walks, feeding, meds, enrichment, grooming, etc.)
- Consider constraints (time available, priority, owner preferences)
- Produce a daily plan and explain why it chose that plan

Your job is to design the system first (UML), then implement the logic in Python, then connect it to the Streamlit UI.

## What you will build

Your final app should:

- Include tests for the most important scheduling behaviors

### 📸 Demo
<a href="demo_mockup.png" target="_blank"><img src='demo_mockup.png' title='PawPal App' width='' alt='PawPal App' class='center-block' /></a>

### 🏗️ System Architecture (UML)
<img src='uml_final.png' title='UML Diagram' width='' alt='UML Diagram' class='center-block' />

```mermaid
classDiagram
    class Owner {
        +String name
        +List[Pet] pets
        +add_pet(Pet pet)
        +get_all_tasks()
    }
    class Pet {
        +String name
        +String species
        +List[Task] tasks
        +add_task(Task task)
    }
    class Task {
        +String description
        +String time
        +int duration_minutes
        +String priority
        +bool is_complete
        +mark_complete()
    }
    class Scheduler {
        +sort_by_time(List[Task] tasks)
        +filter_tasks(List[Task] tasks, bool is_complete)
        +check_conflicts(List[Task] tasks)
        +generate_recurring_tasks(Pet pet)
    }
    Owner "1" -- "*" Pet
    Pet "1" -- "*" Task
    Scheduler ..> Task : processes
```

### 🧠 Smarter Scheduling
PawPal+ uses a "Logic-First" approach to ensure your pet gets the care they need without overlaps.

- **Conflict Detection**: Algorithms check for overlapping time blocks and warn the user.
- **Priority Sorting**: Tasks are sorted chronologically using lambda-based filtering.
- **Recurrence Logic**: Completing a "Daily" task automatically queues up the same task for the next day.
- **Task Filtering**: Filter schedule by completion status to focus on pending routines.

## 🧪 Testing PawPal+

I have built a robust test suite to verify the system's intelligence. Focus areas include chronological order, conflict flagging, and daily task automation.

### Run Tests
```bash
python -m pytest tests/test_pawpal.py
```

**Confidence Level**: ⭐⭐⭐⭐⭐ (Solid logic with 100% test coverage for core features).

## Getting started

### Setup

```bash
python -m venv .venv
source .venv/bin/activate  # Windows: .venv\Scripts\activate
pip install -r requirements.txt
```

### Suggested workflow

1. Read the scenario carefully and identify requirements and edge cases.
2. Draft a UML diagram (classes, attributes, methods, relationships).
3. Convert UML into Python class stubs (no logic yet).
4. Implement scheduling logic in small increments.
5. Add tests to verify key behaviors.
6. Connect your logic to the Streamlit UI in `app.py`.
7. Refine UML so it matches what you actually built.
