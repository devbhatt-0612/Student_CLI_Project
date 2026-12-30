# Student Record Management System

A menu-driven command-line program in Python for managing student records, built with classes and dictionaries.

## Features

- Add a student (roll number, name, age, grade), with duplicate roll numbers rejected
- View a student's record by roll number
- Update a student's name, age or grade
- Remove a student
- Keep count of the students currently stored

## Requirements

- Python 3.6 or later
- No external libraries

## How to Run

Save the program as `student_management.py`, then run:

```bash
python student_management.py
```

## Menu

```
==== STUDENT'S RECORD BOOK ====
1.Add Student
2. View Student's Record
3.Remove Student
4. update student
5.Exit the Record Book!!
```

Enter the number of the action you want and follow the prompts.

## Concepts Used

- Classes, objects and the `__init__` constructor
- A class variable (`num_student`) shared by all students
- A dictionary keyed by roll number for quick lookup
- Functions, loops and conditionals

## Limitations

- Records are stored in memory only and are lost when the program exits.
- Entering text where a number is expected (menu choice, roll number or age) stops the program with a `ValueError`.

## Possible Improvements

- Handle invalid input with `try` / `except`
- Save records to a file or database
- Add an option to list all students
