"""Main menu for the Student Record and Academic Management System."""
from student_operations import (
    add_student, search_student, update_student, delete_student,
    display_students, list_by_department, total_students
)
from academic_operations import (
    calculate_average, calculate_grade, attendance_percentage,
    highest_scorer, academic_summary
)
from report_generator import generate_report
from file_handler import load_data, save_data


def read_number(prompt, minimum=None, maximum=None):
    """Read a number and repeat until it is within the requested range."""
    while True:
        try:
            value = float(input(prompt).strip())
            if minimum is not None and value < minimum:
                print(f"Enter a value of at least {minimum}.")
                continue
            if maximum is not None and value > maximum:
                print(f"Enter a value no greater than {maximum}.")
                continue
            return value
        except ValueError:
            print("Invalid input. Please enter a number.")


def read_marks():
    """Read comma-separated subject marks."""
    while True:
        raw = input("Enter marks separated by commas (example: 78,85,91): ").strip()
        try:
            marks = [float(item.strip()) for item in raw.split(",") if item.strip()]
            if not marks:
                raise ValueError
            if any(mark < 0 or mark > 100 for mark in marks):
                print("Every mark must be between 0 and 100.")
                continue
            return marks
        except ValueError:
            print("Enter one or more valid numbers separated by commas.")


def read_student_details():
    """Collect and validate student details from the terminal."""
    while True:
        roll = input("Roll number: ").strip().upper()
        if roll:
            break
        print("Roll number cannot be empty.")
    name = input("Student name: ").strip()
    while not name:
        print("Name cannot be empty.")
        name = input("Student name: ").strip()
    department = input("Department / course: ").strip().upper()
    while not department:
        print("Department cannot be empty.")
        department = input("Department / course: ").strip().upper()
    email = input("Email address (optional): ").strip()
    marks = read_marks()
    attendance = read_number("Attendance percentage (0-100): ", 0, 100)
    return {
        "roll_number": roll,
        "name": name,
        "department": department,
        "email": email,
        "marks": marks,
        "attendance": attendance
    }


def show_menu():
    print("\n" + "=" * 58)
    print("       STUDENT RECORD AND ACADEMIC MANAGEMENT SYSTEM")
    print("=" * 58)
    print("1.  Register student")
    print("2.  Search student")
    print("3.  Update student")
    print("4.  Delete student")
    print("5.  Display all students")
    print("6.  Calculate student average and grade")
    print("7.  Generate student report card")
    print("8.  Display academic summary")
    print("9.  List students by department")
    print("10. Show total student count")
    print("11. Save records")
    print("0.  Exit")
    print("-" * 58)


def main():
    students = load_data()
    print(f"Loaded {len(students)} student record(s).")

    while True:
        show_menu()
        choice = input("Enter your choice: ").strip()

        if choice == "1":
            details = read_student_details()
            if add_student(students, details):
                save_data(students)
        elif choice == "2":
            roll = input("Enter roll number to search: ").strip()
            student = search_student(students, roll)
            if student:
                display_students([student])
            else:
                print("Student record not found.")
        elif choice == "3":
            roll = input("Enter roll number to update: ").strip()
            student = search_student(students, roll)
            if not student:
                print("Student record not found.")
                continue
            print("Editable fields: name, department, email, marks, attendance")
            field = input("Enter field name: ").strip().lower()
            if field == "marks":
                value = read_marks()
            elif field == "attendance":
                value = read_number("New attendance percentage: ", 0, 100)
            elif field in ("name", "department", "email"):
                value = input(f"Enter new {field}: ").strip()
            else:
                print("Invalid field.")
                continue
            if update_student(students, roll, field, value):
                save_data(students)
        elif choice == "4":
            roll = input("Enter roll number to delete: ").strip()
            if delete_student(students, roll):
                save_data(students)
        elif choice == "5":
            display_students(students)
        elif choice == "6":
            roll = input("Enter roll number: ").strip()
            student = search_student(students, roll)
            if student:
                average = calculate_average(student["marks"])
                print(f"Average: {average:.2f}%")
                print(f"Grade: {calculate_grade(average)}")
                print(f"Attendance: {student['attendance']:.2f}%")
            else:
                print("Student record not found.")
        elif choice == "7":
            roll = input("Enter roll number for report card: ").strip()
            student = search_student(students, roll)
            if student:
                path = generate_report(student)
                print(f"Report card saved to: {path}")
            else:
                print("Student record not found.")
        elif choice == "8":
            summary = academic_summary(students)
            if not summary["count"]:
                print("No student records available.")
            else:
                print(f"Total students: {summary['count']}")
                print(f"Class average: {summary['class_average']:.2f}%")
                print(f"Highest scorer: {summary['top_student']} "
                      f"({summary['top_average']:.2f}%)")
        elif choice == "9":
            department = input("Enter department: ").strip()
            matching = list_by_department(students, department)
            display_students(matching)
        elif choice == "10":
            print(f"Total students: {total_students(students)}")
        elif choice == "11":
            save_data(students)
            print("Records saved.")
        elif choice == "0":
            save_data(students)
            print("All records saved. Thank you for using the system.")
            break
        else:
            print("Invalid menu choice. Select a number from 0 to 11.")


if __name__ == "__main__":
    main()
