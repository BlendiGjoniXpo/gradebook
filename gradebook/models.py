class Student:
    def __init__(self, student_id, name):
        try:
            if student_id < 0 or student_id > 100:
                raise ValueError("Student ID must be a positive integer")
            if not name.strip():
                raise ValueError("Student Name must be a non-empty string")
            self.student_id = student_id
            self.name = name
        except ValueError as e:
            print(f'Student creation error: {e}')

class Course:
    def __init__(self, code, title):
         try:
            if code < 0 or code > 100:
                raise ValueError("Course code must be a positive integer")
            if not title.strip():
                raise ValueError("Course Title must be a non-empty string")
            self.code = code
            self.title  = title.strip()
         except ValueError as e:
             print(f'Course creation error: {e}')

class Enrollment:
    def __init__(self, student_id, course_code, grades):
        try:
            if student_id < 0 or student_id > 100:
                raise ValueError("Student ID must be a positive integer")
            if course_code < 0 or course_code > 100:
                raise ValueError("Course Course Code must be a non-empty string")
            self.student_id = student_id
            self.course_code = course_code
            self.grades = []
        except ValueError as e:
            print(f'Enrollment creation error: {e}')