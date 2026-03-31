import streamlit as st
from pawpal_system import Owner, Pet, Task, Scheduler

st.set_page_config(page_title="PawPal+", page_icon="🐾", layout="centered")

st.title("🐾 PawPal+")

# Initialize session state for Owner and Pet
if "owner" not in st.session_state:
    st.session_state.owner = Owner(name="Jordan")

if "pet" not in st.session_state:
    st.session_state.pet = Pet(name="Mochi", species="dog")
    st.session_state.owner.add_pet(st.session_state.pet)

st.markdown(
    """
Welcome to **PawPal+**, your intelligent pet care planning assistant.
"""
)

# Owner and Pet Info
with st.sidebar:
    st.header("Owner & Pet Settings")
    owner_name = st.text_input("Owner Name", value=st.session_state.owner.name)
    st.session_state.owner.name = owner_name
    
    pet_name = st.text_input("Pet Name", value=st.session_state.pet.name)
    st.session_state.pet.name = pet_name
    
    species = st.selectbox("Species", ["dog", "cat", "other"], 
                           index=["dog", "cat", "other"].index(st.session_state.pet.species))
    st.session_state.pet.species = species

st.divider()

st.subheader("Add Care Task")
col1, col2 = st.columns([2, 1])
with col1:
    task_desc = st.text_input("Task Description", value="Morning Walk")
    task_time = st.text_input("Scheduled Time (HH:MM)", value="08:00")
with col2:
    duration = st.number_input("Duration (min)", min_value=1, max_value=240, value=30)
    priority = st.selectbox("Priority", ["high", "medium", "low"], index=0)

if st.button("Add Task to Schedule"):
    try:
        # Validate time format
        import datetime
        datetime.datetime.strptime(task_time, "%H:%M")
        
        new_task = Task(description=task_desc, time=task_time, duration_minutes=int(duration), priority=priority)
        st.session_state.pet.add_task(new_task)
        st.success(f"Added '{task_desc}' for {st.session_state.pet.name}!")
    except ValueError:
        st.error("Invalid time format. Please use HH:MM (e.g., 14:30)")

# Display current tasks
if st.session_state.pet.tasks:
    st.markdown("### Current Tasks")
    task_data = []
    for t in st.session_state.pet.tasks:
        task_data.append({
            "Time": t.time,
            "Description": t.description,
            "Duration": f"{t.duration_minutes}m",
            "Priority": t.priority,
            "Status": "✅" if t.is_complete else "⏳"
        })
    st.table(task_data)
    
    if st.button("Clear Tasks"):
        st.session_state.pet.tasks = []
        st.rerun()

st.divider()

st.subheader("🗓️ Daily Schedule")

if st.button("Generate & Optimize Schedule"):
    all_tasks = st.session_state.owner.get_all_tasks()
    if not all_tasks:
        st.info("No tasks to schedule.")
    else:
        sorted_tasks = Scheduler.sort_by_time(all_tasks)
        conflicts = Scheduler.check_conflicts(all_tasks)
        
        if conflicts:
            for conflict in conflicts:
                st.warning(conflict)
        else:
            st.success("Schedule is optimized and conflict-free!")
            
        st.markdown("#### Sorted Timeline")
        for i, task in enumerate(sorted_tasks):
            col_a, col_b = st.columns([1, 4])
            with col_a:
                st.write(f"**{task.time}**")
            with col_b:
                st.write(f"{task.description} ({task.duration_minutes} min)")
                if task.priority == "high":
                    st.caption("🔴 High Priority")
                elif task.priority == "medium":
                    st.caption("🟡 Medium Priority")
                else:
                    st.caption("🟢 Low Priority")
            st.divider()
