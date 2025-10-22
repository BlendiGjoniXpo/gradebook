import unittest
from gradebook import service
"""
Tests the program with sample data to cover potential cases, to see if something needs debugging
"""

class TestGradebook(unittest.TestCase):

    def setUp(self):

        service._students.clear()
        service._courses.clear()
        service._enrollments.clear()

    def test_add_student(self):

        service.add_student("Xpo")
        self.assertEqual(len(service._students), 1)
        self.assertEqual(service._students[0]["name"], "Xpo")

    def test_add_grade(self):
        service.add_student("Filan")
        service.add_course("CS101", "Intro to CS")
        service.enroll(1, "CS101")

        service.add_grade(1, "CS101", 95)
        self.assertEqual(service._enrollments[0]["grades"], [95])

        result = service.add_grade(2, "CS101", 80)
        self.assertIsInstance(result, str)

    def test_compute_average(self):

        service.add_student("Xponiann")
        service.add_course("CS2FUN", "CS2 Fundamentals")
        service.enroll(1, "CS2FUN")

        avg = service.compute_average(1, "CS2FUN")
        self.assertIsNone(avg)

        service.add_grade(1, "CS2FUN", 80)
        service.add_grade(1, "CS2FUN", 90)
        avg = service.compute_average(1, "CS2FUN")
        self.assertEqual(avg, 85)

if __name__ == "__main__":
    unittest.main()
