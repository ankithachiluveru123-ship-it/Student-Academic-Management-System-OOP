"""Academic calculations for marks, grades, attendance and summaries."""


def calculate_average(marks):
    """Return the arithmetic mean of marks; return 0 for an empty list."""
    if not marks:
        return 0.0
    return sum(marks) / len(marks)


def calculate_grade(average):
    """Convert an average percentage into a letter grade."""
    if not 0 <= average <= 100:
        raise ValueError("Average must be between 0 and 100.")
    if average >= 90:
        return "A+"
    if average >= 80:
        return "A"
    if average >= 70:
        return "B"
    if average >= 60:
        return "C"
    if average >= 50:
        return "D"
    if average >= 40:
        return "E"
    return "F"


def attendance_percentage(attended, total):
    """Calculate attendance percentage after validating the counts."""
    if total <= 0 or attended < 0 or attended > total:
        raise ValueError("Invalid attendance counts.")
    return attended / total * 100


def highest_scorer(students):
    """Return the student with the highest average, or None."""
    if not students:
        return None
    return max(students, key=lambda student: calculate_average(student["marks"]))


def academic_summary(students):
    """Return class-level statistics in a dictionary."""
    if not students:
        return {
            "count": 0,
            "class_average": 0.0,
            "top_student": "",
            "top_average": 0.0
        }

    top = highest_scorer(students)
    averages = [calculate_average(student["marks"]) for student in students]
    return {
        "count": len(students),
        "class_average": sum(averages) / len(averages),
        "top_student": top["name"],
        "top_average": calculate_average(top["marks"])
    }
