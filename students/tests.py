from django.test import TestCase
from .models import Classroom, Student

class StudentTest(TestCase):

    def test_student_creation(self):
        classroom = Classroom.objects.create(
            name="7A",
            academic_year="2026",
        )
        student = Student.objects.create(
            name="Ahmad",
            email="ahmad@example.com",
            age=20,
            classroom=classroom,
        )

        self.assertEqual(student.name, "Ahmad")
        self.assertEqual(student.age, 20)
        self.assertEqual(student.email, "ahmad@example.com")
        self.assertEqual(student.classroom, classroom)

from rest_framework.test import APITestCase
from rest_framework import status

class StudentAPITest(APITestCase):

    def test_get_students(self):
        classroom = Classroom.objects.create(
            name="7A",
            academic_year="2026",
        )
        Student.objects.create(
            name="Budi",
            email="budi@example.com",
            age=19,
            classroom=classroom,
        )

        response = self.client.get("/api/students/")

        self.assertEqual(
            response.status_code,
            status.HTTP_200_OK
        )

        self.assertEqual(len(response.data), 1)