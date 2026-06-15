from django.db import models
from courses.models import Course
from accounts.models import Teacher


class Subject(models.Model):
    """Model representing a subject/module within a course and semester."""
    SEMESTER_CHOICES = [(str(i), f'Semester {i}') for i in range(1, 9)]

    subject_name = models.CharField(max_length=200)
    subject_code = models.CharField(max_length=20, unique=True)
    course = models.ForeignKey(
        Course, on_delete=models.CASCADE, related_name='subjects'
    )
    semester = models.CharField(max_length=2, choices=SEMESTER_CHOICES)
    teacher = models.ForeignKey(
        Teacher, on_delete=models.SET_NULL, null=True, blank=True,
        related_name='subjects'
    )

    def __str__(self):
        return f"{self.subject_name} ({self.subject_code})"

    class Meta:
        ordering = ['course', 'semester', 'subject_name']
