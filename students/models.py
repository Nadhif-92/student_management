from django.db import models
from django.core.validators import MinValueValidator, MaxValueValidator
from django.db.models import Avg

# Create your models here.
class Classroom(models.Model):
    name = models.CharField(max_length=50)
    academic_year = models.CharField(max_length=20)

    def __str__(self):
        return f"{self.name} - {self.academic_year}"
    
class Student(models.Model):
    name = models.CharField(max_length=100)
    age = models.PositiveIntegerField()
    email = models.EmailField(unique=True)
    classroom = models.ForeignKey(
        Classroom,
        on_delete=models.CASCADE
    )

    def __str__(self):
        return self.name

class Attendance(models.Model):
    class Meta:
        constraints = [
            models.UniqueConstraint(
                fields=["student", "classroom", "date"],
                name="unique_student_attendance_per_day"
            )
        ]

    STATUS_CHOICES = [
        ("Present", "Hadir"),
        ("Excused", "Izin"),
        ("Sick", "Sakit"),
        ("Absent", "Alfa"),
    ]

    student = models.ForeignKey(
        Student,
        on_delete=models.CASCADE
    )

    classroom = models.ForeignKey(
        Classroom,
        on_delete=models.CASCADE
    )

    date = models.DateField()

    status = models.CharField(
        max_length=10,
        choices=STATUS_CHOICES
    )

    def __str__(self):
        return f"{self.student.name} - {self.date}"


class Grade(models.Model):
    student = models.ForeignKey(
        Student,
        on_delete=models.CASCADE
    )

    classroom = models.ForeignKey(
        Classroom,
        on_delete=models.CASCADE
    )

    subject = models.CharField(max_length=100)

    score = models.FloatField(
        validators=[
            MinValueValidator(0),
            MaxValueValidator(100)
        ]
    )

    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f"{self.student.name} - {self.subject}"