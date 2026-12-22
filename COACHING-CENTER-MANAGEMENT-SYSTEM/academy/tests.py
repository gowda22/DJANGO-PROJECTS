from django.test import TestCase
from .models import Course, Student


class AcademyModelTests(TestCase):
    def test_course_string_representation(self):
        course = Course.objects.create(name="Python", duration="3 months", fees="5000.00")
        self.assertEqual(str(course), "Python")

    def test_student_string_representation(self):
        student = Student.objects.create(
            full_name="Asha Rao",
            email="asha@example.com",
            phone="9876543210",
        )
        self.assertEqual(str(student), "Asha Rao")
