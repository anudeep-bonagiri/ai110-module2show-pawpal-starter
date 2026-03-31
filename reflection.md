# PawPal+ Project Reflection

## 1. System Design

**a. Initial design**

- **Core Actions**:
    1.  **Add Pet**: Register a new pet with the system.
    2.  **Schedule Task**: Assign a specific care task (e.g., walk, feeding) to a pet at a specific time.
    3.  **View Daily Schedule**: Generate and view a sorted list of tasks for the day, identifying any conflicts.

- **Classes**:
    - `Owner`: Manages the list of pets and overall preferences.
    - `Pet`: Holds pet info and their specific tasks.
    - `Task`: Dataclass for task details (description, time, status, etc.).
    - `Scheduler`: The logic engine for sorting, recurrence, and conflict detection.

**b. Design changes**

- Originally, the `Scheduler` only sorted tasks.
- **Change**: Added `is_daily` and `generate_recurring_tasks` to handle the "Smart" feature requirement. This required adding a flag to the `Task` dataclass that influence the `Pet` object's state.

---

## 2. Scheduling Logic and Tradeoffs

**a. Constraints and priorities**

- **Constraints**: Time strings ("HH:MM") and Task durations (minutes).
- **Priorities**: High, Medium, Low (represented as visual cues in UI).
- **Decision**: Time is the primary constraint (absolute timeline), while priority is used for user visibility and highlighting potential stress points.

**b. Tradeoffs**

- **Tradeoff**: The scheduler currently only checks for conflicts within a single pet's task list and does not account for owner-wide resource constraints (e.g., trying to walk two different pets at the same time).
- **Reasoning**: This keeps the initial logic layer simple and focused on the pet's direct needs. It is a reasonable starting point for a modular MVP where pets are treated as independent entities.

---

## 3. AI Collaboration

**a. How you used AI**

- Used for **UML generation** (Mermaid.js) and scaffolding the `Dataclasses`.
- Helpful Prompts: "Generate a Mermaid diagram for these four classes" and "How can I make this sorting algorithm more Pythonic using lambda?"

**b. Judgment and verification**

- The AI suggested using `timedelta` for recurrence. I modified this to create a "Next Day" task label to make it clearer for the user in a stateless Streamlit app.
- Verified logic using `pytest` to ensure 100% pass rate on edge cases like midnight tasks.

---

## 4. Testing and Verification

**a. What you tested**

- **Behaviors**: Sorting accuracy, conflict detection for overlaps, marking tasks complete, and recurrence generation.
- **Importance**: Ensures that adding a new "Morning Walk" doesn't silently collide with "Breakfast."

**b. Confidence**

- **Confidence**: 100% on core logic; 8 passed tests.
- **Next steps**: Multi-owner support and cross-timezone handling.

---

## 5. Reflection

**a. What went well**

- The separation of concerns between `pawpal_system.py` (logic) and `app.py` (UI) made testing very easy.

**b. What you would improve**

- I would add a persistent database (SQLite) instead of `st.session_state` to keep data between server restarts.

**c. Key takeaway**

- Designing the system (UML first) saves a massive amount of time during the "wiring" phase of UI development.
