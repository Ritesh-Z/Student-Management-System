from django.db import models


class Course(models.Model):
    """Model representing an academic course/program (e.g., B.Tech CSE)."""
    course_name = models.CharField(max_length=200)
    course_code = models.CharField(max_length=20, unique=True)
    duration = models.CharField(max_length=50, help_text='e.g., 4 Years')

    def __str__(self):
        return f"{self.course_name} ({self.course_code})"

    class Meta:
        ordering = ['course_name']
