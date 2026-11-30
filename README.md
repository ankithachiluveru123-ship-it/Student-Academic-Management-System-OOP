# Student Record and Academic Management System (Version 3)

A modular, menu-driven Python application for managing student information, marks, attendance, academic grades and report cards. Student records are stored permanently in a JSON file.

## Features

- Register, search, update and delete student records
- Display all students and filter by department
- Validate roll numbers, marks and attendance
- Calculate average marks and grades
- Calculate attendance percentage from attendance counts (utility function)
- Find the highest-scoring student and calculate class statistics
- Generate an individual report card as a text file
- Save and load records using JSON file handling
- Handle missing files, invalid JSON and invalid user input
- Unit tests using Python's built-in `unittest`

## Requirements

- Python 3.9 or newer recommended
- Visual Studio Code
- Python extension for VS Code
- No external Python packages

## Project structure

```text
Student-Record-Academic-Management-System/
├── main.py
├── student_operations.py
├── academic_operations.py
├── file_handler.py
├── report_generator.py
├── data/
│   └── students.json
├── reports/
├── documentation/
├── screenshots/
├── tests/
│   └── test_student_system.py
├── README.md
├── requirements.txt
└── .gitignore
```

## Run in VS Code

1. Install Python 3 and the Microsoft Python extension in VS Code.
2. Download or clone this repository.
3. In VS Code, select **File → Open Folder** and open the project folder.
4. Open **Terminal → New Terminal**.
5. Check Python is available:

   ```bash
   python --version
   ```

6. Run the program:

   ```bash
   python main.py
   ```

   On some Windows installations, use:

   ```powershell
   py main.py
   ```

The program creates the `data` and `reports` folders when needed. All changes are saved to `data/students.json`.

## Grade scale

| Average | Grade |
|---:|:---|
| 90–100 | A+ |
| 80–89.99 | A |
| 70–79.99 | B |
| 60–69.99 | C |
| 50–59.99 | D |
| 40–49.99 | E |
| Below 40 | F |

The grade is calculated from the arithmetic average of the marks entered. All marks are assumed to be out of 100.

## Run tests

From the project root, run:

```bash
python -m unittest discover -s tests -v
```

## Data storage

Records are stored in `data/students.json`. Each record contains:

- `roll_number`
- `name`
- `department`
- `email`
- `marks` (list of numbers)
- `attendance` (percentage from 0 to 100)

Keep a backup of this file before manually editing it. Do not upload real student personal information to a public repository. Use fictional data for demonstrations.

## GitHub upload

If creating a new repository:

```bash
git init
git add .
git commit -m "Add Student Record and Academic Management System"
git branch -M main
git remote add origin https://github.com/YOUR-USERNAME/Student-Record-Academic-Management-System.git
git push -u origin main
```

Replace `YOUR-USERNAME` with your GitHub username. If the repository already exists, use its actual URL and check its existing files before pushing.

## Limitations and future improvements

- This is a local, single-user, command-line project; it is not a multi-user web application.
- Marks are stored as a list without subject names. A future version could store subject-to-mark mappings.
- Attendance is stored as a percentage. The helper function can calculate a percentage from attended and total classes.
- JSON is suitable for a small student project; a larger deployment should consider SQLite or another database.

## Academic project workflow

Problem understanding → Algorithm design → Flowcharts → Pseudocode → Modular design → Python implementation → Testing → Documentation.
