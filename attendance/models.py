from django.db import models
from students.models import Student
from subjects.models import Subject


class Attendance(models.Model):
    """
    Model to track student attendance for each subject on a given date.
    Each record represents one student's attendance status for one subject on one day.
    """
    STATUS_CHOICES = (
        ('Present', 'Present'),
        ('Absent', 'Absent'),
    )

    student = models.ForeignKey(
        Student,
        on_delete=models.CASCADE,
        related_name='attendances',
        help_text='The student whose attendance is being recorded'
    )
    subject = models.ForeignKey(
        Subject,
        on_delete=models.CASCADE,
        related_name='attendances',
        help_text='The subject for which attendance is being recorded'
    )
    date = models.DateField(help_text='Date of the lecture')
    status = models.CharField(
        max_length=10,
        choices=STATUS_CHOICES,
        default='Present',
        help_text='Attendance status: Present or Absent'
    )

    class Meta:
        unique_together = ('student', 'subject', 'date')
        ordering = ['-date']
        verbose_name = 'Attendance Record'
        verbose_name_plural = 'Attendance Records'

    def __str__(self):
        return f"{self.student.name} - {self.subject.subject_name} - {self.date} - {self.status}"
