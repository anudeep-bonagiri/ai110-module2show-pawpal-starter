from pawpal_system import Owner, Pet, Task, Scheduler

def demo():
    # Setup owner and pets
    owner = Owner(name="Jordan")
    mochi = Pet(name="Mochi", species="dog")
    juni = Pet(name="Juni", species="cat")
    
    owner.add_pet(mochi)
    owner.add_pet(juni)
    
    # Add tasks for Mochi
    mochi.add_task(Task("Morning Walk", "08:00", 30, "high"))
    mochi.add_task(Task("Breakfast", "08:15", 15, "high"))  # CONFLICT with walk!
    mochi.add_task(Task("Lunch", "12:00", 20, "medium", is_complete=True))
    
    # Add tasks for Juni
    juni.add_task(Task("Feeding", "07:30", 10, "high"))
    juni.add_task(Task("Playtime", "15:00", 30, "low"))
    
    # Get all tasks
    all_tasks = owner.get_all_tasks()
    
    # Demonstrate Filtering
    completed_tasks = Scheduler.filter_tasks(all_tasks, is_complete=True)
    pending_tasks = Scheduler.filter_tasks(all_tasks, is_complete=False)
    
    # Demonstrate Sorting
    sorted_pending = Scheduler.sort_by_time(pending_tasks)
    
    print(f"--- {owner.name}'s Daily Schedule (Refined) ---")
    print(f"\n✅ Completed Tasks ({len(completed_tasks)}):")
    for task in completed_tasks:
        print(f"  - {task.description} at {task.time}")
        
    print(f"\n⏳ Pending Schedule ({len(pending_tasks)}):")
    for task in sorted_pending:
        print(f"  - {task.time}: {task.description} ({task.duration_minutes} min, Priority: {task.priority})")
    
    print("\n--- Conflict Report ---")
    conflicts = Scheduler.check_conflicts(all_tasks)
    if conflicts:
        for conflict in conflicts:
            print(f"⚠️ {conflict}")
    else:
        print("✅ No schedule conflicts detected.")

if __name__ == "__main__":
    demo()
