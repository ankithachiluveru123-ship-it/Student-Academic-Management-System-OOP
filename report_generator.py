"""Generate individual student report cards as text files."""
from pathlib import Path
from academic_operations import calculate_average, calculate_grade

BASE_DIR = Path(__file__).resolve().parent
REPORT_DIR = BASE_DIR / "reports"


def generate_report(student):
    """Create a report card text file and return its path."""
    REPORT_DIR.mkdir(parents=True, exist_ok=True)
    marks = student["marks"]
    average = calculate_average(marks)
    grade = calculate_grade(average)
    lines = [
        "=" * 48,
        "             STUDENT REPORT CARD",
        "=" * 48,
        f"Roll Number : {student['roll_number']}",
        f"Name        : {student['name']}",
        f"Department  : {student['department']}",
        "-" * 48,
        "Subject-wise marks"
    ]
    for number, mark in enumerate(marks, start=1):
        lines.append(f"Subject {number:<3}: {mark:.2f} / 100")
    lines.extend([
        "-" * 48,
        f"Average     : {average:.2f}%",
        f"Grade       : {grade}",
        f"Attendance  : {student['attendance']:.2f}%",
        "=" * 48
    ])
    safe_roll = "".join(char for char in student["roll_number"]
                        if char.isalnum() or char in "-_")
    report_path = REPORT_DIR / f"report_{safe_roll}.txt"
    report_path.write_text("\n".join(lines) + "\n", encoding="utf-8")
    return report_path
