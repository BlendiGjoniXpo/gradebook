import argparse
from gradebook import service
import logging

"""
Implements cli function to get commands and save/load data.
"""
def main():
    parser = argparse.ArgumentParser(description="GradeBook Management System - Xponian Program")
    subparsers = parser.add_subparsers(dest="command", required=True)

    student_parser = subparsers.add_parser("add-student", help="Add a new student")
    student_parser.add_argument("--name", required=True, help="The name of the student")

    course_parser = subparsers.add_parser("add-course", help="Add a new course")
    course_parser.add_argument("--title", required=True, help="The title of the course")
    course_parser.add_argument("--code", required=True, help="The course code")

    enroll_parser = subparsers.add_parser("enroll", help="Add a new enrollment")
    enroll_parser.add_argument("--student_id", required=True, help="Student ID", type=int)
    enroll_parser.add_argument("--course", required=True, help="Course ID")

    grade_parser = subparsers.add_parser("add-grade", help="Add a new grade for a student")
    grade_parser.add_argument("--student_id", required=True, help="Student ID", type=int)
    grade_parser.add_argument("--course", required=True, help="Course code")
    grade_parser.add_argument("--grade", required=True, help="Grade", type=int)

    list_parser = subparsers.add_parser("list", help="List all students, courses, or enrollments")
    list_parser.add_argument("what", choices=["students", "courses", "enrollments"], help="What to list")

    avg_parser = subparsers.add_parser("avg", help="Calculate average grade for a student")
    avg_parser.add_argument("--student_id", required=True, help="Student ID", type=int)
    avg_parser.add_argument("--course", required=True, help="Course code")

    gpa_parser = subparsers.add_parser("gpa", help="Calculate GPA grade for a student")
    gpa_parser.add_argument("--student_id", required=True, help="Student ID", type=int)

    args = parser.parse_args()

#Print friendly messages and handle errors with try/except (e.g., unknown IDs, unenrolled student/course).

    try:
        if args.command == "add-student":
            try:
                name = service.parse_student_name(args.name)
                service.add_student(name)
            except ValueError as e:
                print(f"Invalid input: {e}")

        elif args.command == "add-course":
            try:
                code = service.parse_course_code(args.code)
                title = service.parse_course_title(args.title)
                service.add_course(code, title)
            except ValueError as e:
                print(f"Invalid input: {e}")

        elif args.command == "enroll":
            try:
                student_id = service.parse_student_id(args.student_id)
                course = service.parse_course_code(args.course)
                service.enroll(student_id, course)
            except ValueError as e:
                print(f"Invalid input: {e}")

        elif args.command == "add-grade":
            try:
                student_id = service.parse_student_id(args.student_id)
                course = service.parse_course_code(args.course)
                grade = service.parse_grade(args.grade)
                service.add_grade(student_id, course, grade)
            except ValueError as e:
                print(f"Invalid input: {e}")

        elif args.command == "list":
            if args.what == "students":
                service.list_students()
            elif args.what == "courses":
                service.list_courses()
            elif args.what == "enrollments":
                service.list_enrollments()

        elif args.command == "avg":
            avg = service.compute_average(args.student_id, args.course)
            if avg is None:
                print("No grades found")
            else:
                print(f"Average for student {args.student_id} in {args.course}: {avg}")

        elif args.command == "gpa":
            gpa = service.compute_gpa(args.student_id)
            if gpa is None:
                print("No GPA found")
            else:
                print(f"GPA for student {args.student_id}: {gpa}")

    except ValueError as e:
        logging.error(f"Invalid input: {e}")
        print(f"Invalid input: {e}")
    except Exception as e:
        logging.error(f"Unexpected error: {e}")
        print(f"Error: {e}")

if __name__ == "__main__":
    main()


