from gradebook.models import Student, Course, Enrollment
from gradebook.storage import load_data, save_data

_data = load_data()
_students = _data.get("students", [])
_courses = _data.get("courses", [])
_enrollments = _data.get("enrollments", [])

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
    _students.append(student)
    _save()
    print("Student: "+student.name+" added")

def list_students():
    for s in sorted(_students, key=lambda x: x["name"].lower()):
        print(f"{s['id']}: {s['name']}")

def add_course(code, title):
    for course in _courses:
        if course["code"] == code or course["title"] == title:
            print("Course already exists")
            return
    course = Course(code, title)
    _courses.append(course)
    _save()

def list_courses():
    for c in sorted(_courses, key=lambda x: x["code"]):
        print(f"{c['code']}: {c['title']}")


def enroll(student_id, course_code):
    for enrollment in _enrollments:
        if enrollment["student_id"] == student_id and enrollment["course_code"] == course_code:
            print("Enrollment "+enrollment["enrollment_code"]+" added")
            return
    enrollment = Enrollment(student_id, course_code)
    _enrollments.append(enrollment)
    _save()

def list_enrollments():
    for course in sorted(_courses, key=lambda x: x["title"]):
        print(f"\nCourse: {course['title']} ({course['code']})")
        found = False
        for enrollment in _enrollments:
            if enrollment["course_code"] == course["course_code"]:
                for student in _students:
                    if student["student_id"] == enrollment["student_id"]:
                        print("Student: "+student["name"]+" grades: "+enrollment["grades"])
                        found = True
        if not found:
            print("No enrollment for "+course["title"])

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
            if avg is None:
                total += avg
                count += 1
    if count == 0:
        return None
    return total / count