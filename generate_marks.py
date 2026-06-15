import os
import django
import random

os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'student_management.settings')
django.setup()

from students.models import Student
from subjects.models import Subject
from results.models import Marks

students = Student.objects.all()
subjects = Subject.objects.all()
created = 0

for s in students:
    student_subjects = subjects.filter(course=s.course, semester=s.semester)
    for sub in student_subjects:
        obj, was_created = Marks.objects.get_or_create(
            student=s, 
            subject=sub, 
            defaults={'marks': random.randint(35, 95)}
        )
        if was_created:
            created += 1

print(f'Successfully created {created} marks records.')
