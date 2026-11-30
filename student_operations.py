"""Functions for creating, finding, updating and deleting student records."""


def search_student(students, roll_number):
    """Return a student matching a roll number, or None."""
    target = str(roll_number).strip().upper()
    for student in students:
        if student["roll_number"].upper() == target:
            return student
    return None


def add_student(students, details):
    """Add a validated student record. Return True when successful."""
    roll = str(details.get("roll_number", "")).strip().upper()
    name = str(details.get("name", "")).strip()
    department = str(details.get("department", "")).strip().upper()
    email = str(details.get("email", "")).strip()
    marks = details.get("marks", [])
    attendance = details.get("attendance")

    if not roll or not name or not department:
        print("Roll number, name and department are required.")
        return False
    if search_student(students, roll):
        print("A student with this roll number already exists.")
        return False
    if not isinstance(marks, list) or not marks:
        print("At least one subject mark is required.")
        return False
    try:
        numeric_marks = [float(mark) for mark in marks]
        attendance_value = float(attendance)
    except (TypeError, ValueError):
        print("Marks and attendance must be numeric.")
        return False
    if any(mark < 0 or mark > 100 for mark in numeric_marks):
        print("Marks must be between 0 and 100.")
        return False
    if not 0 <= attendance_value <= 100:
        print("Attendance must be between 0 and 100.")
        return False

    students.append({
        "roll_number": roll,
        "name": name,
        "department": department,
        "email": email,
        "marks": numeric_marks,
        "attendance": attendance_value
    })
    print("Student registered successfully.")
    return True


def update_student(students, roll_number, field, value):
    """Update an allowed field of an existing student."""
    student = search_student(students, roll_number)
    if student is None:
        print("Student record not found.")
        return False

    field = str(field).strip().lower()
    if field not in {"name", "department", "email", "marks", "attendance"}:
        print("This field cannot be updated.")
        return False

    if field in {"name", "department", "email"}:
        cleaned = str(value).strip()
        if field in {"name", "department"} and not cleaned:
            print(f"{field.title()} cannot be empty.")
            return False
        student[field] = cleaned.upper() if field == "department" else cleaned
    elif field == "marks":
        try:
            marks = [float(mark) for mark in value]
        except (TypeError, ValueError):
            print("Marks must be numeric.")
            return False
        if not marks or any(mark < 0 or mark > 100 for mark in marks):
            print("Enter marks between 0 and 100.")
            return False
        student["marks"] = marks
    else:
        try:
            attendance = float(value)
        except (TypeError, ValueError):
            print("Attendance must be numeric.")
            return False
        if not 0 <= attendance <= 100:
            print("Attendance must be between 0 and 100.")
            return False
        student["attendance"] = attendance

    print("Student record updated successfully.")
    return True


def delete_student(students, roll_number):
    """Delete a student by roll number."""
    student = search_student(students, roll_number)
    if student is None:
        print("Student record not found.")
        return False
    students.remove(student)
    print("Student record deleted successfully.")
    return True


def display_students(records):
    """Display student records in a readable format."""
    if not records:
        print("No student records available.")
        return
    print("-" * 72)
    for student in records:
        marks = ", ".join(f"{mark:g}" for mark in student["marks"])
        print(f"Roll number : {student['roll_number']}")
        print(f"Name        : {student['name']}")
        print(f"Department  : {student['department']}")
        print(f"Email       : {student.get('email', '') or 'Not provided'}")
        print(f"Marks       : {marks}")
        print(f"Attendance  : {student['attendance']:.2f}%")
        print("-" * 72)


def list_by_department(students, department):
    """Return all students belonging to a department."""
    target = str(department).strip().upper()
    return [student for student in students
            if student["department"].upper() == target]


def total_students(students):
    """Return the number of student records."""
    return len(students)
