"""
Management command to import data from CSV files into the database.

Usage:
    python manage.py import_csv                    # Import all CSVs from sample_data/
    python manage.py import_csv --file courses     # Import only courses
    python manage.py import_csv --file teachers    # Import only teachers
    python manage.py import_csv --file subjects    # Import only subjects
    python manage.py import_csv --file students    # Import only students
    python manage.py import_csv --dir path/to/dir  # Import from custom directory
"""

import csv
import os
from datetime import datetime
from django.core.management.base import BaseCommand, CommandError
from django.conf import settings

from courses.models import Course
from accounts.models import Teacher
from subjects.models import Subject
from students.models import Student


class Command(BaseCommand):
    help = 'Import data from CSV files (courses, teachers, subjects, students)'

    def add_arguments(self, parser):
        parser.add_argument(
            '--file',
            type=str,
            help='Specific file to import: courses, teachers, subjects, students',
        )
        parser.add_argument(
            '--dir',
            type=str,
            default=os.path.join(settings.BASE_DIR, 'sample_data'),
            help='Directory containing CSV files (default: sample_data/)',
        )

    def handle(self, *args, **options):
        csv_dir = options['dir']
        target_file = options.get('file')

        if not os.path.exists(csv_dir):
            raise CommandError(f'Directory not found: {csv_dir}')

        # Import order matters: courses → teachers → subjects → students
        importers = {
            'courses': self.import_courses,
            'teachers': self.import_teachers,
            'subjects': self.import_subjects,
            'students': self.import_students,
        }

        if target_file:
            if target_file not in importers:
                raise CommandError(f'Invalid file name. Choose from: {", ".join(importers.keys())}')
            importers[target_file](csv_dir)
        else:
            # Import all in order
            self.stdout.write(self.style.WARNING('\n[+] Importing all CSV data...\n'))
            for name, importer in importers.items():
                importer(csv_dir)
            self.stdout.write(self.style.SUCCESS('\n[OK] All data imported successfully!\n'))

    def import_courses(self, csv_dir):
        """Import courses from courses.csv"""
        filepath = os.path.join(csv_dir, 'courses.csv')
        if not os.path.exists(filepath):
            self.stdout.write(self.style.WARNING(f'[WARN] Skipping: {filepath} not found'))
            return

        self.stdout.write(self.style.HTTP_INFO('Importing Courses...'))
        created, skipped = 0, 0

        with open(filepath, 'r', encoding='utf-8-sig') as f:
            reader = csv.DictReader(f)
            for row in reader:
                obj, was_created = Course.objects.get_or_create(
                    course_code=row['course_code'].strip(),
                    defaults={
                        'course_name': row['course_name'].strip(),
                        'duration': row['duration'].strip(),
                    }
                )
                if was_created:
                    created += 1
                else:
                    skipped += 1

        self.stdout.write(self.style.SUCCESS(f'   [OK] Courses: {created} created, {skipped} skipped (already exist)'))

    def import_teachers(self, csv_dir):
        """Import teachers from teachers.csv"""
        filepath = os.path.join(csv_dir, 'teachers.csv')
        if not os.path.exists(filepath):
            self.stdout.write(self.style.WARNING(f'[WARN] Skipping: {filepath} not found'))
            return

        self.stdout.write(self.style.HTTP_INFO('Importing Teachers...'))
        created, skipped = 0, 0

        with open(filepath, 'r', encoding='utf-8-sig') as f:
            reader = csv.DictReader(f)
            for row in reader:
                obj, was_created = Teacher.objects.get_or_create(
                    teacher_id=row['teacher_id'].strip(),
                    defaults={
                        'name': row['name'].strip(),
                        'email': row['email'].strip(),
                        'phone': row.get('phone', '').strip(),
                        'qualification': row.get('qualification', '').strip(),
                    }
                )
                if was_created:
                    created += 1
                else:
                    skipped += 1

        self.stdout.write(self.style.SUCCESS(f'   [OK] Teachers: {created} created, {skipped} skipped (already exist)'))

    def import_subjects(self, csv_dir):
        """Import subjects from subjects.csv (requires courses and teachers to exist)"""
        filepath = os.path.join(csv_dir, 'subjects.csv')
        if not os.path.exists(filepath):
            self.stdout.write(self.style.WARNING(f'[WARN] Skipping: {filepath} not found'))
            return

        self.stdout.write(self.style.HTTP_INFO('Importing Subjects...'))
        created, skipped, errors = 0, 0, 0

        with open(filepath, 'r', encoding='utf-8-sig') as f:
            reader = csv.DictReader(f)
            for row in reader:
                try:
                    course = Course.objects.get(course_code=row['course_code'].strip())
                except Course.DoesNotExist:
                    self.stdout.write(self.style.ERROR(f'   [ERR] Course not found: {row["course_code"]} (for subject {row["subject_name"]})'))
                    errors += 1
                    continue

                teacher = None
                teacher_id = row.get('teacher_id', '').strip()
                if teacher_id:
                    try:
                        teacher = Teacher.objects.get(teacher_id=teacher_id)
                    except Teacher.DoesNotExist:
                        self.stdout.write(self.style.WARNING(f'   [WARN] Teacher not found: {teacher_id} (assigning None)'))

                obj, was_created = Subject.objects.get_or_create(
                    subject_code=row['subject_code'].strip(),
                    defaults={
                        'subject_name': row['subject_name'].strip(),
                        'course': course,
                        'semester': row['semester'].strip(),
                        'teacher': teacher,
                    }
                )
                if was_created:
                    created += 1
                else:
                    skipped += 1

        self.stdout.write(self.style.SUCCESS(f'   [OK] Subjects: {created} created, {skipped} skipped, {errors} errors'))

    def import_students(self, csv_dir):
        """Import students from students.csv (requires courses to exist)"""
        filepath = os.path.join(csv_dir, 'students.csv')
        if not os.path.exists(filepath):
            self.stdout.write(self.style.WARNING(f'[WARN] Skipping: {filepath} not found'))
            return

        self.stdout.write(self.style.HTTP_INFO('Importing Students...'))
        created, skipped, errors = 0, 0, 0

        with open(filepath, 'r', encoding='utf-8-sig') as f:
            reader = csv.DictReader(f)
            for row in reader:
                try:
                    course = Course.objects.get(course_code=row['course_code'].strip())
                except Course.DoesNotExist:
                    self.stdout.write(self.style.ERROR(f'   [ERR] Course not found: {row["course_code"]} (for student {row["name"]})'))
                    errors += 1
                    continue

                # Parse date of birth
                dob = None
                dob_str = row.get('date_of_birth', '').strip()
                if dob_str:
                    try:
                        dob = datetime.strptime(dob_str, '%Y-%m-%d').date()
                    except ValueError:
                        self.stdout.write(self.style.WARNING(f'   [WARN] Invalid date format for {row["name"]}: {dob_str}'))

                obj, was_created = Student.objects.get_or_create(
                    student_id=row['student_id'].strip(),
                    defaults={
                        'roll_number': row['roll_number'].strip(),
                        'name': row['name'].strip(),
                        'email': row['email'].strip(),
                        'phone_number': row.get('phone_number', '').strip(),
                        'address': row.get('address', '').strip(),
                        'date_of_birth': dob,
                        'course': course,
                        'semester': row['semester'].strip(),
                    }
                )
                if was_created:
                    created += 1
                else:
                    skipped += 1

        self.stdout.write(self.style.SUCCESS(f'   [OK] Students: {created} created, {skipped} skipped, {errors} errors'))
