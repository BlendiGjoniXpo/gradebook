import os
import json
"""
Seeds sample data to have something to work with on first run 
"""

FILE_PATH = "data/gradebook.json"

os.makedirs(os.path.dirname(FILE_PATH), exist_ok=True)

students = [
    {"id": 1, "name": "Blendi"},
    {"id": 2, "name": "Profa"},
    {"id": 3, "name": "Xponian"}
]

courses = [
    {"code": "PE2INT", "title": "Python Essentials 2 : Intermediate"},
    {"code": "PA201", "title": "Python Advanced 1"}
]

enrollments = [
    {"student_id": 1, "course_code": "CS101", "grades": [95, 90, 87]},
    {"student_id": 1, "course_code": "CS2FUN", "grades": [70, 65, 65]},
    {"student_id": 2, "course_code": "CS101", "grades": [80, 85]},
    {"student_id": 3, "course_code": "CS2FUN", "grades": [90, 92]}
]

data = {
    "students": students,
    "courses": courses,
    "enrollments": enrollments
}

with open(FILE_PATH, "w", encoding="utf-8") as f:
    json.dump(data, f, indent=4)

print(f"Sample data saved to {FILE_PATH}")
