import unittest

from student import Student
from student_gui import add_course


class StudentRegistrationTests(unittest.TestCase):
    def setUp(self):
        self.student = Student("1001", "Deniz Kaya", "Computer Information Systems")

    def test_profile(self):
        self.assertEqual(self.student.get_profile(),
                         "1001 | Deniz Kaya | Computer Information Systems")

    def test_blank_code(self):
        self.assertFalse(add_course(self.student, "  ")[0])
        self.assertEqual(self.student.get_course_count(), 0)

    def test_course_registration(self):
        self.assertTrue(add_course(self.student, "AII003")[0])
        self.assertEqual(self.student.get_course_count(), 1)
        self.assertTrue(add_course(self.student, "CIS386")[0])
        self.assertEqual(self.student.get_course_count(), 2)

    def test_duplicate_with_case_and_whitespace(self):
        self.assertTrue(add_course(self.student, "AII003")[0])
        self.assertFalse(add_course(self.student, "  aii003 ")[0])
        self.assertEqual(self.student.get_course_count(), 1)


if __name__ == "__main__":
    unittest.main()
