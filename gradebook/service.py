from gradebook.models import Student, Course, Enrollment
from gradebook.storage import load_data, save_data

_data = load_data()
_students = _data.get("students", [])
_courses = _data.get("courses", [])
_enrollments = _data.get("enrollments", [])

"""Business logic, all functions of the program that have to work with data, saving loading."""

def _save():
    save_data({
        "students": _students,
        "courses": _courses,
        "enrollments": _enrollments
    })

def add_student(name):
    new_id = 1
    for student in _students:
        if student["student_id"] >= new_id:
            new_id = student["student_id"] + 1
    student = Student(new_id, name)
    _students.append({"student_id": new_id, "name": name})
    _save()
    print("Student: "+student.name+" added")

def list_students():
    for s in sorted(_students, key=lambda x: x["name"].lower()):
        print(f"{s['student_id']}: {s['name']}")

def add_course(code, title):
    for course in _courses:
        if course["course_code"] == code or course["course_title"] == title:
            print("Course already exists")
            return
    course = Course(code, title)
    _courses.append({"course_code": code, "course_title": title})
    _save()

def list_courses():
    for c in sorted(_courses, key=lambda x: x["course_code"]):
        print(f"{c['course_code']}: {c['course_title']}")


def enroll(student_id, course_code):
    for enrollment in _enrollments:
        if enrollment["student_id"] == student_id and enrollment["course_code"] == course_code:
            print("Enrollment "+enrollment["enrollment_code"]+" added")
            return
    enrollment = Enrollment(student_id, course_code)
    _enrollments.append({"student_id": student_id, "course_code": course_code, "grades": []})
    _save()

def list_enrollments():
    for course in sorted(_courses, key=lambda x: x["course_title"]):
        print(f"\nCourse: {course['course_title']} ({course['course_code']})")
        found = False
        for enrollment in _enrollments:
            if enrollment["course_code"] == course["course_code"]:
                for student in _students:
                    if student["student_id"] == enrollment["student_id"]:
                        print("Student: "+student["name"]+" grades: "+str(enrollment["grades"]))
                        found = True
        if not found:
            print("No enrollment for "+course["course_title"])

def add_grade(student_id, course_code, grade):
    for enrollment in _enrollments:
        if enrollment["student_id"] == student_id and enrollment["course_code"] == course_code:
            Enrollment(student_id, course_code, [grade])
            enrollment["grades"].append(grade)
            _save()
            return
    return("Enrollment not found for this student: "+student_id+" and course "+course_code)

def compute_average(student_id, course_code):
    for enrollment in _enrollments:
        if enrollment["course_code"] == course_code and enrollment["student_id"] == student_id:
            if len(enrollment["grades"]) == 0:
                return None
            total = 0
            for grade in enrollment["grades"]:
                total += grade
            return total / len(enrollment["grades"])
    return None

def compute_gpa(student_id):
    total = 0
    count = 0
    for enrollment in _enrollments:
        if enrollment["student_id"] == student_id:
            avg = compute_average(student_id, enrollment["course_code"])
            if avg is not None:
                total += avg
                count += 1
    if count == 0:
        return None
    return total / count


"""
3. Input validation: implement small helper functions (e.g., parse_grade) that raise
ValueError on invalid input and catch them in the CLI to display user-friendly
messages 
"""

def parse_student_id(sid):
    try:
        sid = int(sid)
    except ValueError:
        raise ValueError("Student ID must be a number")
    if sid <= 0:
        raise ValueError("Student ID must be positive")
    return sid

def parse_student_name(name):
    name = name.strip()
    if not name:
        raise ValueError("Student name cannot be empty")
    return name

def parse_course_code(code):
    code = code.strip()
    if not (1 <= len(code) <= 6):
        raise ValueError("Course code must be between 1 and 6 characters")
    return code

def parse_course_title(title):
    title = title.strip()
    if not title:
        raise ValueError("Course title cannot be empty")
    return title

def parse_grade(grade):
    try:
        g = int(grade)
    except ValueError:
        raise ValueError("Grade must be a number")
    if not (0 <= g <= 100):
        raise ValueError("Grade must be between 0 and 100")
    return g