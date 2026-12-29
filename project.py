import sqlite3
from datetime import date


DATABASE = "studytrack.db"


def get_connection(db_path=DATABASE):
    """Create and return a database connection."""
    connection = sqlite3.connect(db_path)
    connection.row_factory = sqlite3.Row
    return connection


def initialize_database(db_path=DATABASE):
    """Create database tables if they do not exist."""

    connection = get_connection(db_path)

    connection.execute("""
        CREATE TABLE IF NOT EXISTS tasks (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            title TEXT NOT NULL,
            subject TEXT NOT NULL,
            due_date TEXT NOT NULL,
            priority TEXT NOT NULL,
            completed INTEGER DEFAULT 0
        )
    """)

    connection.execute("""
        CREATE TABLE IF NOT EXISTS study_sessions (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            subject TEXT NOT NULL,
            minutes INTEGER NOT NULL,
            study_date TEXT NOT NULL
        )
    """)

    connection.commit()
    connection.close()

def validate_task_data(title, subject, due_date, priority):
    """Validate task information."""

    if not isinstance(title, str) or not title.strip():
        raise ValueError("Task title cannot be empty.")

    if not isinstance(subject, str) or not subject.strip():
        raise ValueError("Subject cannot be empty.")

    if not isinstance(due_date, str):
        raise ValueError("Invalid date.")

    try:
        parsed_date = date.fromisoformat(due_date)

        if parsed_date.isoformat() != due_date:
            raise ValueError

    except ValueError:
        raise ValueError("Date must use YYYY-MM-DD format.")

    if not isinstance(priority, str):
        raise ValueError("Invalid priority.")

    if priority.lower() not in ("low", "medium", "high"):
        raise ValueError("Priority must be low, medium, or high.")


def add_task(title, subject, due_date, priority, db_path=DATABASE):
    """Add a new task to the database."""

    validate_task_data(title, subject, due_date, priority)

    connection = get_connection(db_path)

    try:
        cursor = connection.execute(
            """
            INSERT INTO tasks (title, subject, due_date, priority)
            VALUES (?, ?, ?, ?)
            """,
            (title.strip(), subject.strip(), due_date, priority.lower())
        )

        connection.commit()
        return cursor.lastrowid

    finally:
        connection.close()


def get_tasks(db_path=DATABASE):
    """Return all tasks."""

    connection = get_connection(db_path)

    try:
        tasks = connection.execute(
            "SELECT * FROM tasks ORDER BY due_date"
        ).fetchall()

        return [dict(task) for task in tasks]

    finally:
        connection.close()


def update_task(task_id, title, subject, due_date, priority, db_path=DATABASE):
    """Update an existing task."""

    validate_task_data(title, subject, due_date, priority)

    connection = get_connection(db_path)

    try:
        cursor = connection.execute(
            """
            UPDATE tasks
            SET title = ?, subject = ?, due_date = ?, priority = ?
            WHERE id = ?
            """,
            (title.strip(), subject.strip(), due_date, priority.lower(), task_id)
        )

        connection.commit()
        return cursor.rowcount > 0

    finally:
        connection.close()


def delete_task(task_id, db_path=DATABASE):
    """Delete a task."""

    connection = get_connection(db_path)

    try:
        cursor = connection.execute(
            "DELETE FROM tasks WHERE id = ?",
            (task_id,)
        )

        connection.commit()
        return cursor.rowcount > 0

    finally:
        connection.close()


def mark_task_completed(task_id, db_path=DATABASE):
    """Mark a task as completed."""

    connection = get_connection(db_path)

    try:
        cursor = connection.execute(
            "UPDATE tasks SET completed = 1 WHERE id = ?",
            (task_id,)
        )

        connection.commit()
        return cursor.rowcount > 0

    finally:
        connection.close()


def validate_session_data(subject, minutes, study_date):

    if not isinstance(subject, str) or not subject.strip():
        raise ValueError("Subject cannot be empty.")

    if type(minutes) != int or minutes <= 0:
        raise ValueError("Study time must be a positive integer.")

    if not isinstance(study_date, str):
        raise ValueError("Invalid date.")

    try:
        parsed_date = date.fromisoformat(study_date)

        if parsed_date.isoformat() != study_date:
            raise ValueError

    except ValueError:
        raise ValueError("Date must use YYYY-MM-DD format.")


def add_study_session(subject, minutes, study_date=None, db_path=DATABASE):
    """Add a new study session."""

    if study_date is None:
        study_date = date.today().isoformat()

    validate_session_data(subject, minutes, study_date)

    connection = get_connection(db_path)

    try:
        cursor = connection.execute(
            """
            INSERT INTO study_sessions (subject, minutes, study_date)
            VALUES (?, ?, ?)
            """,
            (subject.strip(), minutes, study_date)
        )

        connection.commit()
        return cursor.lastrowid

    finally:
        connection.close()


def get_study_sessions(db_path=DATABASE):
    """Return all study sessions."""

    connection = get_connection(db_path)

    try:
        sessions = connection.execute(
            """
            SELECT * FROM study_sessions
            ORDER BY study_date DESC
            """
        ).fetchall()

        return [dict(session) for session in sessions]

    finally:
        connection.close()


def get_study_stats(db_path=DATABASE):
    """Calculate overall and subject-based study statistics."""

    connection = get_connection(db_path)

    try:
        overall = connection.execute(
            """
            SELECT COUNT(*) AS total_sessions,
                   COALESCE(SUM(minutes), 0) AS total_minutes
            FROM study_sessions
            """
        ).fetchone()

        subjects = connection.execute(
            """
            SELECT subject,
                   SUM(minutes) AS total_minutes
            FROM study_sessions
            GROUP BY subject
            ORDER BY total_minutes DESC
            """
        ).fetchall()

        return {
            "total_sessions": overall["total_sessions"],
            "total_minutes": overall["total_minutes"],
            "subjects": [dict(row) for row in subjects]
        }

    finally:
        connection.close()

def display_tasks():
    """Display all tasks."""

    tasks = get_tasks()

    if not tasks:
        print("\nNo tasks found.")
        return

    print("\n========== YOUR TASKS ==========")

    for task in tasks:
        status = "Completed" if task["completed"] else "Pending"

        print(f"\nID: {task['id']}")
        print(f"Title: {task['title']}")
        print(f"Subject: {task['subject']}")
        print(f"Due date: {task['due_date']}")
        print(f"Priority: {task['priority'].upper()}")
        print(f"Status: {status}")


def display_sessions():
    """Display all study sessions."""

    sessions = get_study_sessions()

    if not sessions:
        print("\nNo study sessions found.")
        return

    print("\n========== STUDY SESSIONS ==========")

    for session in sessions:
        print(
            f"\nID: {session['id']} | "
            f"Subject: {session['subject']} | "
            f"Minutes: {session['minutes']} | "
            f"Date: {session['study_date']}"
        )


def display_stats():
    """Display study statistics."""

    stats = get_study_stats()

    print("\n========== STUDY STATISTICS ==========")
    print(f"Total sessions: {stats['total_sessions']}")
    print(f"Total study time: {stats['total_minutes']} minutes")
    print(f"Total study hours: {stats['total_minutes'] / 60:.2f}")

    print("\nStudy time by subject:")

    if not stats["subjects"]:
        print("No study data available.")
        return

    for subject in stats["subjects"]:
        print(
            f"{subject['subject']}: "
            f"{subject['total_minutes']} minutes"
        )


def get_task_id():
    """Get a valid task ID from the user."""

    while True:
        try:
            task_id = int(input("Enter task ID: "))

            if task_id <= 0:
                print("Task ID must be a positive number.")
                continue

            return task_id

        except ValueError:
            print("Please enter a valid number.")


def add_task_menu():
    """Collect information and add a task."""

    try:
        title = input("Task title: ")
        subject = input("Subject: ")
        due_date = input("Due date (YYYY-MM-DD): ")
        priority = input("Priority (low/medium/high): ")

        task_id = add_task(title, subject, due_date, priority)

        print(f"\nTask added successfully! ID: {task_id}")

    except ValueError as error:
        print(f"Error: {error}")


def update_task_menu():
    """Collect information and update a task."""

    task_id = get_task_id()

    if task_id is None:
        return

    try:
        title = input("New title: ")
        subject = input("New subject: ")
        due_date = input("New due date (YYYY-MM-DD): ")
        priority = input("New priority (low/medium/high): ")

        if update_task(task_id, title, subject, due_date, priority):
            print("Task updated successfully.")
        else:
            print("Task not found.")

    except ValueError as error:
        print(f"Error: {error}")


def delete_task_menu():
    """Delete a task selected by the user."""

    task_id = get_task_id()

    confirmation = input(
        "Are you sure you want to delete this task? (y/n): "
    ).strip().lower()

    if confirmation != "y":
        print("Deletion cancelled.")
        return

    if delete_task(task_id):
        print("Task deleted successfully.")
    else:
        print("Task not found.")


def complete_task_menu():
    """Mark a task as completed."""

    task_id = get_task_id()

    if task_id is None:
        return

    if mark_task_completed(task_id):
        print("Task marked as completed.")
    else:
        print("Task not found.")


def add_session_menu():
    """Collect information and add a study session."""

    try:
        subject = input("Subject: ")
        minutes = int(input("Study duration in minutes: "))

        study_date = input(
            "Study date (YYYY-MM-DD, press Enter for today): "
        )

        if not study_date:
            study_date = None

        session_id = add_study_session(subject, minutes, study_date)

        print(f"Study session added successfully! ID: {session_id}")

    except ValueError as error:
        print(f"Error: {error}")

def main():
    initialize_database()

    while True:
        print("\n" + "=" * 40)
        print("       STUDYTRACK")
        print("    Smart Study Planner")
        print("=" * 40)

        print("1. Add a new task")
        print("2. View all tasks")
        print("3. Update a task")
        print("4. Delete a task")
        print("5. Mark task as completed")
        print("6. Add a study session")
        print("7. View study sessions")
        print("8. View study statistics")
        print("9. Exit")

        print("=" * 40)

        choice = input("Choose an option (1-9): ").strip()

        if choice == "1":
            add_task_menu()

        elif choice == "2":
            display_tasks()

        elif choice == "3":
            update_task_menu()

        elif choice == "4":
            delete_task_menu()

        elif choice == "5":
            complete_task_menu()

        elif choice == "6":
            add_session_menu()

        elif choice == "7":
            display_sessions()

        elif choice == "8":
            display_stats()

        elif choice == "9":
            print("\nThank you for using StudyTrack!")
            break

        else:
            print("\nInvalid choice. Please select 1 to 9.")


if __name__ == "__main__":
    main()
