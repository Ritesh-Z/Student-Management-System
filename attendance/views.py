from django.shortcuts import render, redirect
from django.contrib.auth.decorators import login_required
from django.contrib import messages
from django.db.models import Count, Q

from accounts.decorators import teacher_required
from students.models import Student
from subjects.models import Subject
from courses.models import Course
from .models import Attendance
from .forms import AttendanceFilterForm


@login_required
@teacher_required
def take_attendance(request):
    """
    Teacher view for taking attendance.
    
    Workflow:
    1. GET: Display the filter form (course, subject, date selection).
    2. POST with 'fetch_students': Fetch and display students for the selected
       course with Present/Absent radio buttons.
    3. POST with 'save_attendance': Save attendance records for all students,
       creating new records or updating existing ones.
    """
    students = None
    selected_course = None
    selected_subject = None
    selected_date = None
    form = AttendanceFilterForm()

    if request.method == 'POST':
        form = AttendanceFilterForm(request.POST)

        if form.is_valid():
            selected_course = form.cleaned_data['course']
            selected_subject = form.cleaned_data['subject']
            selected_date = form.cleaned_data['date']

            # --- Fetch students for attendance marking ---
            if 'fetch_students' in request.POST:
                students = Student.objects.filter(course=selected_course)

                if not students.exists():
                    messages.info(request, 'No students found for the selected course.')

            # --- Save attendance records ---
            elif 'save_attendance' in request.POST:
                students = Student.objects.filter(course=selected_course)
                saved_count = 0

                for student in students:
                    # Each student's status is submitted as 'status_<id>' field
                    status = request.POST.get(f'status_{student.id}', 'Absent')

                    # Use get_or_create to avoid duplicates; update if exists
                    attendance_record, created = Attendance.objects.get_or_create(
                        student=student,
                        subject=selected_subject,
                        date=selected_date,
                        defaults={'status': status}
                    )

                    if not created:
                        # Record already exists — update the status
                        attendance_record.status = status
                        attendance_record.save()

                    saved_count += 1

                messages.success(
                    request,
                    f'Attendance saved successfully for {saved_count} students.'
                )
                return redirect('take_attendance')

    context = {
        'form': form,
        'students': students,
        'selected_course': selected_course,
        'selected_subject': selected_subject,
        'selected_date': selected_date,
    }
    return render(request, 'attendance/take_attendance.html', context)


@login_required
@teacher_required
def attendance_report(request):
    """
    Teacher view for viewing attendance reports with optional filters.
    
    Supports filtering by:
    - Course
    - Subject
    - Date range (start_date to end_date)
    """
    attendance_records = Attendance.objects.select_related('student', 'subject').all()
    courses = Course.objects.all()
    subjects = Subject.objects.all()

    # --- Apply optional filters from GET parameters ---
    course_id = request.GET.get('course')
    subject_id = request.GET.get('subject')
    start_date = request.GET.get('start_date')
    end_date = request.GET.get('end_date')

    if course_id:
        attendance_records = attendance_records.filter(student__course_id=course_id)
    if subject_id:
        attendance_records = attendance_records.filter(subject_id=subject_id)
    if start_date:
        attendance_records = attendance_records.filter(date__gte=start_date)
    if end_date:
        attendance_records = attendance_records.filter(date__lte=end_date)

    context = {
        'attendance_records': attendance_records,
        'courses': courses,
        'subjects': subjects,
        'selected_course': course_id,
        'selected_subject': subject_id,
        'start_date': start_date,
        'end_date': end_date,
    }
    return render(request, 'attendance/attendance_report.html', context)


@login_required
def student_attendance(request):
    """
    Student view for viewing their own attendance summary.
    
    Calculates per-subject attendance statistics:
    - total_lectures: Total number of attendance records for each subject
    - present_count: Number of times the student was marked Present
    - absent_count: Number of times the student was marked Absent
    - percentage: (present_count / total_lectures) * 100
    """
    # Get the student profile linked to the currently logged-in user
    if not hasattr(request.user, 'student_profile'):
        return render(request, 'attendance/student_attendance.html', {'attendance_data': []})
    student = request.user.student_profile

    # Retrieve all subjects the student has attendance records for
    subjects = Subject.objects.filter(attendances__student=student).distinct()

    attendance_data = []
    for subject in subjects:
        total_lectures = Attendance.objects.filter(
            student=student,
            subject=subject
        ).count()

        present_count = Attendance.objects.filter(
            student=student,
            subject=subject,
            status='Present'
        ).count()

        absent_count = total_lectures - present_count

        # Calculate attendance percentage; avoid division by zero
        percentage = (present_count / total_lectures * 100) if total_lectures > 0 else 0

        attendance_data.append({
            'subject': subject.subject_name,
            'total': total_lectures,
            'present': present_count,
            'absent': absent_count,
            'percentage': round(percentage, 2),
        })

    context = {
        'student': student,
        'attendance_data': attendance_data,
    }
    return render(request, 'attendance/student_attendance.html', context)
