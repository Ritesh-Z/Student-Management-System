from django.db import models
from students.models import Student
from subjects.models import Subject


class Marks(models.Model):
    """
    Model to store marks/grades for a student in a particular subject.
    The grade is auto-calculated based on the marks value during save.
    """
    student = models.ForeignKey(
        Student,
        on_delete=models.CASCADE,
        related_name='marks',
        help_text='The student whose marks are being recorded'
    )
    subject = models.ForeignKey(
        Subject,
        on_delete=models.CASCADE,
        related_name='marks',
        help_text='The subject for which marks are being recorded'
    )
    marks = models.IntegerField(
        default=0,
        help_text='Marks obtained out of 100'
    )
    grade = models.CharField(
        max_length=5,
        blank=True,
        help_text='Auto-calculated grade based on marks'
    )

    class Meta:
        unique_together = ('student', 'subject')
        verbose_name = 'Marks'
        verbose_name_plural = 'Marks'

    def save(self, *args, **kwargs):
        """Auto-calculate grade based on marks before saving."""
        if self.marks >= 90:
            self.grade = 'A+'
        elif self.marks >= 80:
            self.grade = 'A'
        elif self.marks >= 70:
            self.grade = 'B'
        elif self.marks >= 60:
            self.grade = 'C'
        elif self.marks >= 40:
            self.grade = 'D'
        else:
            self.grade = 'Fail'
        super().save(*args, **kwargs)

    def __str__(self):
        return f"{self.student.name} - {self.subject.subject_name} - {self.marks} ({self.grade})"
