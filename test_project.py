import pytest
from project import (
    initialize_database,
    validate_task_data,
    validate_session_data,
    add_task,
    get_tasks,
    update_task,
    delete_task,
    mark_task_completed,
    add_study_session,
    get_study_sessions,
    get_study_stats,
)

from project import (
    initialize_database,
    validate_task_data,
    add_task,
    get_tasks,
    update_task,
    delete_task,
    mark_task_completed,
    add_study_session,
    get_study_sessions,
    get_study_stats,
)


@pytest.fixture
def database(tmp_path):
    """Create a separate temporary database for each test."""
    db_path = str(tmp_path / "test.db")
    initialize_database(db_path)
    return db_path


def test_validate_task_data():
    validate_task_data(
        "Physics Homework",
        "Physics",
        "2027-01-05",
        "high"
    )

    with pytest.raises(ValueError):
        validate_task_data("", "Physics", "2027-01-05", "high")

    with pytest.raises(ValueError):
        validate_task_data("Homework", "Physics", "invalid-date", "high")

    with pytest.raises(ValueError):
        validate_task_data("Homework", "Physics", "2027-01-05", "urgent")


def test_add_and_get_tasks(database):
    task_id = add_task(
        "Physics Homework",
        "Physics",
        "2027-01-05",
        "high",
        db_path=database
    )

    tasks = get_tasks(db_path=database)

    assert len(tasks) == 1
    assert tasks[0]["id"] == task_id
    assert tasks[0]["title"] == "Physics Homework"
    assert tasks[0]["subject"] == "Physics"
    assert tasks[0]["completed"] == 0


def test_update_task(database):
    task_id = add_task(
        "Old Title",
        "Physics",
        "2027-01-05",
        "low",
        db_path=database
    )

    result = update_task(
        task_id,
        "New Title",
        "Math",
        "2027-01-10",
        "high",
        db_path=database
    )

    assert result is True

    tasks = get_tasks(db_path=database)

    assert tasks[0]["title"] == "New Title"
    assert tasks[0]["subject"] == "Math"
    assert tasks[0]["priority"] == "high"

    assert update_task(
        999,
        "Title",
        "Math",
        "2027-01-10",
        "high",
        db_path=database
    ) is False


def test_delete_task(database):
    task_id = add_task(
        "Task to delete",
        "Physics",
        "2027-01-05",
        "medium",
        db_path=database
    )

    assert delete_task(task_id, db_path=database) is True
    assert get_tasks(db_path=database) == []

    assert delete_task(999, db_path=database) is False


def test_mark_task_completed(database):
    task_id = add_task(
        "Complete homework",
        "Physics",
        "2027-01-05",
        "high",
        db_path=database
    )

    assert mark_task_completed(task_id, db_path=database) is True

    tasks = get_tasks(db_path=database)

    assert tasks[0]["completed"] == 1

    assert mark_task_completed(999, db_path=database) is False


def test_study_sessions(database):
    session_id = add_study_session(
        "Physics",
        90,
        "2027-01-05",
        db_path=database
    )

    add_study_session(
        "Python",
        60,
        "2027-01-05",
        db_path=database
    )

    sessions = get_study_sessions(db_path=database)

    assert len(sessions) == 2
    assert sessions[0]["id"] == session_id

    stats = get_study_stats(db_path=database)

    assert stats["total_sessions"] == 2
    assert stats["total_minutes"] == 150

    assert stats["subjects"][0]["subject"] == "Physics"
    assert stats["subjects"][0]["total_minutes"] == 90


def test_invalid_study_session(database):
    with pytest.raises(ValueError):
        add_study_session(
            "Physics",
            -30,
            "2027-01-05",
            db_path=database
        )

    with pytest.raises(ValueError):
        add_study_session(
            "",
            60,
            "2027-01-05",
            db_path=database
        )

    with pytest.raises(ValueError):
        add_study_session(
            "Physics",
            60,
            "invalid-date",
            db_path=database
        )

def test_validate_session_data():
    validate_session_data("Physics", 90, "2027-01-05")

    with pytest.raises(ValueError):
        validate_session_data("", 90, "2027-01-05")

    with pytest.raises(ValueError):
        validate_session_data("Physics", -10, "2027-01-05")

    with pytest.raises(ValueError):
        validate_session_data("Physics", 90, "invalid-date")
