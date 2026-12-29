## StudyTrack – Smart Study Planner

**CS50P Final Project**

# Overview

StudyTrack is a command-line study planner developed using Python. It is designed to help students organize their academic tasks, manage deadlines, record study sessions, and monitor their learning progress.

Managing academic responsibilities can become challenging when students have multiple assignments, different deadlines, and study goals. StudyTrack provides a simple solution by bringing task management and study tracking together in one application.

The application uses SQLite to store information permanently. This means that tasks and study sessions remain saved even after the program is closed and can be accessed the next time it runs.

# Features

Task Management

StudyTrack allows users to:

- Add new academic tasks with a title, subject, due date, and priority.
- View all saved tasks, including their IDs and completion status.
- Update existing tasks.
- Delete tasks after confirmation.
- Mark tasks as completed.

Each task has a priority level: low, medium, or high. Tasks are displayed in order of their due dates.

Study Session Tracking

Users can also manage their study sessions:

- Record a study session by entering a subject and duration in minutes.
- Set a specific study date or use the current date.
- View previously recorded study sessions.
- Monitor total study time and the number of sessions.
- View the total study time for each subject.

These features help students understand how they spend their study time and track their learning activities.

# Input Validation

Input validation is an important part of StudyTrack. The application checks task and study session information before saving it to the database.

For example:

- Task titles and subjects cannot be empty.
- Due dates must follow the YYYY-MM-DD format.
- Task priorities must be low, medium, or high.
- Study durations must be positive integers.
- Study session subjects and dates must be valid.

Invalid inputs raise appropriate errors instead of being stored in the database.

# Technologies Used

- Python: Main programming language.
- SQLite: Database management and permanent data storage.
- Pytest: Automated testing.

SQLite is accessed through Python's built-in "sqlite3" module, so no separate database installation is required.

# Project Structure

- "project.py": Contains the main application, database operations, input validation, and command-line interface.
- "test_project.py": Contains automated tests for the application's functions.
- "requirements.txt": Lists the external dependency required for testing.
- ".gitignore": Specifies files that should not be tracked by Git.
- "LICENSE": Contains the MIT License.

The database file, "studytrack.db", is created automatically when the application initializes if it does not already exist.

# Installation and Usage

First, clone the repository:

git clone https://github.com/Ftmzahra-Hassani/StudyTrack.git

Navigate to the project directory:

cd StudyTrack

Install the required dependency:

pip install -r requirements.txt

Run the application:

python project.py

The application displays a menu with nine options for managing tasks, recording study sessions, viewing statistics, and exiting the program.

# Running Tests

StudyTrack includes eight automated tests written with pytest.

To run the tests, use:

pytest -v

The tests cover task creation, retrieval, updating, deletion, completion, input validation, study session management, and study statistics. They use temporary databases to keep test data separate from the application's database.

All eight tests pass successfully.

# Demo Video

Watch the project demonstration:

"StudyTrack – CS50P Final Project" (https://youtu.be/6-gVhhyoZjY)

What I Learned

Developing StudyTrack was an opportunity to apply the Python concepts learned throughout CS50's Introduction to Programming with Python.

Through this project, I gained practical experience with Python functions, exception handling, input validation, SQLite database operations, and automated testing with pytest.
It also helped me understand how to organize a multi-feature Python application and test its functionality.

# Author

**Fatemehzahra Hassani**

GitHub:(https://github.com/Ftmzahra-Hassani)

Developed as the final project for CS50's Introduction to Programming with Python.
