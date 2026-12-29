# Student Class Diagram to Code

This project maps a Student UML class diagram to Python.

## Student Class Diagram

```
+ -------------------------------------------------- +
|  Student                                           |
+ -------------------------------------------------- +
|  - _student_id: str                                |
|  - _full_name: str                                 |
|  - _department: str                                |
|  - _courses: list[str]                             |
+ -------------------------------------------------- +
|  + __init__(student_id, full_name, department)     |
|  + register_course(course_code): None              |
|  + get_course_count(): int                         |
|  + get_profile(): str                              |
+ -------------------------------------------------- +
```

## Run the program

`python student.py`

## Graphical User Interface (AII003 Final Project)

The Tkinter GUI uses the same Student class in `student.py`.

### Run the GUI

Requires Python 3.9+ with Tkinter available. To check Tkinter:

```bash
python -m tkinter
```

Open the student registration window:

```bash
python student_gui.py
```

### Features

- Displays the sample student's profile.
- Registers a course using its course code.
- Displays all registered courses and the current total.
- Rejects empty and duplicate course codes (case-insensitive).

The GUI calls `get_profile()`, `register_course()` and `get_course_count()` on the existing Student object. Data is kept in memory while the application is open.

### Quick test

```bash
python -m unittest -v
```
