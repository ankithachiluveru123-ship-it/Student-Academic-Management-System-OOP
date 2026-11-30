"""JSON file operations used for permanent student record storage."""
import json
from pathlib import Path

BASE_DIR = Path(__file__).resolve().parent
DATA_DIR = BASE_DIR / "data"
DATA_FILE = DATA_DIR / "students.json"
DATA_LOAD_FAILED = False


def load_data():
    """Load records from JSON. Missing file means a new empty database."""
    global DATA_LOAD_FAILED
    DATA_LOAD_FAILED = False
    try:
        DATA_DIR.mkdir(parents=True, exist_ok=True)
        if not DATA_FILE.exists():
            return []
        with DATA_FILE.open("r", encoding="utf-8") as file:
            records = json.load(file)
        if not isinstance(records, list):
            raise ValueError("Student data file must contain a JSON list.")
        return records
    except json.JSONDecodeError as error:
        DATA_LOAD_FAILED = True
        print(f"Warning: student data file is invalid JSON: {error}")
        print("Starting with an empty record list. The original file is not overwritten.")
        return []
    except OSError as error:
        DATA_LOAD_FAILED = True
        print(f"Unable to read student data: {error}")
        return []


def save_data(students):
    """Save all records safely to a temporary file, then replace the data file."""
    if DATA_LOAD_FAILED:
        print("Save cancelled: fix or back up the existing data file before saving.")
        return False
    try:
        DATA_DIR.mkdir(parents=True, exist_ok=True)
        temporary_file = DATA_FILE.with_suffix(".tmp")
        with temporary_file.open("w", encoding="utf-8") as file:
            json.dump(students, file, indent=4, ensure_ascii=False)
        temporary_file.replace(DATA_FILE)
        return True
    except (OSError, TypeError) as error:
        print(f"Unable to save student records: {error}")
        return False
