from django.db import models
from django.contrib.auth.models import User
from courses.models import Course


class Student(models.Model):
    """Model representing a student enrolled in a course."""
    SEMESTER_CHOICES = [(str(i), f'Semester {i}') for i in range(1, 9)]

    user = models.OneToOneField(
        User, on_delete=models.SET_NULL, null=True, blank=True,
        related_name='student_profile'
    )
    student_id = models.CharField(max_length=20, unique=True)
    roll_number = models.CharField(max_length=20)
    name = models.CharField(max_length=200)
    email = models.EmailField()
    phone_number = models.CharField(max_length=15, blank=True)
    address = models.TextField(blank=True)
    date_of_birth = models.DateField(null=True, blank=True)
    course = models.ForeignKey(
        Course, on_delete=models.SET_NULL, null=True, related_name='students'
    )
    semester = models.CharField(
        max_length=2, choices=SEMESTER_CHOICES, default='1'
    )
    profile_picture = models.ImageField(
        upload_to='student_pics/', blank=True, null=True
    )

    def __str__(self):
        return f"{self.name} ({self.roll_number})"

    class Meta:
        ordering = ['roll_number']
