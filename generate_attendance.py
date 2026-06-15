import os
import django
import random
from datetime import timedelta, date

os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'student_management.settings')
django.setup()

from students.models import Student
from subjects.models import Subject
from attendance.models import Attendance

students = Student.objects.all()
subjects = Subject.objects.all()
created = 0

# Generate attendance for the last 5 days
today = date.today()
dates = [today - timedelta(days=i) for i in range(5)]

for s in students:
    student_subjects = subjects.filter(course=s.course, semester=s.semester)
    for sub in student_subjects:
        for d in dates:
            # 80% chance of being Present
            status = 'Present' if random.random() < 0.8 else 'Absent'
            
            obj, was_created = Attendance.objects.get_or_create(
                student=s, 
                subject=sub, 
                date=d,
                defaults={'status': status}
            )
            if was_created:
                created += 1

print(f'Successfully created {created} attendance records.')
