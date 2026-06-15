from django.shortcuts import render, redirect, get_object_or_404
from django.contrib.auth.decorators import login_required
from django.contrib import messages
from django.http import HttpResponse
from django.template.loader import get_template
from django.db.models import Sum

from accounts.decorators import teacher_required
from students.models import Student
from subjects.models import Subject
from courses.models import Course
from .models import Marks
from .forms import MarksForm


@login_required
@teacher_required
def add_marks(request):
    """
    Teacher view to add marks for a student in a subject.
    
    If a marks record already exists for the student+subject combination,
    redirects to the update view with an informational message.
    """
    if request.method == 'POST':
        form = MarksForm(request.POST)

        if form.is_valid():
            student = form.cleaned_data['student']
            subject = form.cleaned_data['subject']

            # Check if marks already exist for this student+subject pair
            existing_marks = Marks.objects.filter(
                student=student,
                subject=subject
            ).first()

            if existing_marks:
                messages.warning(
                    request,
                    f'Marks already exist for {student.name} in {subject.subject_name}. '
                    f'Redirecting to update page.'
                )
                return redirect('update_marks', pk=existing_marks.pk)

            form.save()
            messages.success(request, 'Marks added successfully.')
            return redirect('marks_list')
    else:
        form = MarksForm()

    context = {
        'form': form,
        'title': 'Add Marks',
    }
    return render(request, 'results/add_marks.html', context)


@login_required
@teacher_required
def update_marks(request, pk):
    """
    Teacher view to update an existing marks record.
    Reuses the same template as add_marks with a different title.
    """
    marks_record = get_object_or_404(Marks, pk=pk)

    if request.method == 'POST':
        form = MarksForm(request.POST, instance=marks_record)

        if form.is_valid():
            form.save()
            messages.success(request, 'Marks updated successfully.')
            return redirect('marks_list')
    else:
        form = MarksForm(instance=marks_record)

    context = {
        'form': form,
        'title': 'Update Marks',
    }
    return render(request, 'results/add_marks.html', context)


@login_required
@teacher_required
def marks_list(request):
    """
    Teacher view to list all marks records with optional filtering
    by course and/or subject.
    """
    marks_records = Marks.objects.select_related('student', 'subject').all()
    courses = Course.objects.all()
    subjects = Subject.objects.all()

    # --- Apply optional filters from GET parameters ---
    course_id = request.GET.get('course')
    subject_id = request.GET.get('subject')

    if course_id:
        marks_records = marks_records.filter(student__course_id=course_id)
    if subject_id:
        marks_records = marks_records.filter(subject_id=subject_id)

    context = {
        'marks_list': marks_records,
        'courses': courses,
        'subjects': subjects,
        'selected_course': course_id,
        'selected_subject': subject_id,
    }
    return render(request, 'results/marks_list.html', context)


@login_required
def student_results(request):
    """
    Student view to see their own results across all subjects.
    
    Calculates:
    - Individual subject marks and grades
    - Total percentage: sum(marks) / (number_of_subjects * 100) * 100
    """
    # Get the student profile linked to the currently logged-in user
    if not hasattr(request.user, 'student_profile'):
        return render(request, 'results/student_results.html', {'student': None, 'marks': [], 'total_percentage': 0})
    student = request.user.student_profile

    # Fetch all marks for this student with related subject data
    marks_records = Marks.objects.filter(student=student).select_related('subject')

    # Calculate total percentage
    total_marks = 0
    subject_count = marks_records.count()

    for record in marks_records:
        total_marks += record.marks

    total_percentage = (total_marks / (subject_count * 100) * 100) if subject_count > 0 else 0

    context = {
        'student': student,
        'marks': marks_records,
        'total_marks': total_marks,
        'subject_count': subject_count,
        'total_percentage': round(total_percentage, 2),
    }
    return render(request, 'results/student_results.html', context)


@login_required
def generate_report_pdf(request, student_id):
    """
    Generate a PDF report card for the specified student.
    
    Uses xhtml2pdf (pisa) to convert an HTML template into a downloadable PDF.
    The report includes:
    - Student name, roll number, course, semester
    - Table of subjects with marks and grades
    - Total percentage
    """
    from xhtml2pdf import pisa
    import io

    student = get_object_or_404(Student, pk=student_id)
    marks_records = Marks.objects.filter(student=student).select_related('subject')

    # Calculate total percentage
    total_marks = 0
    subject_count = marks_records.count()

    for record in marks_records:
        total_marks += record.marks

    total_percentage = (total_marks / (subject_count * 100) * 100) if subject_count > 0 else 0

    context = {
        'student': student,
        'marks': marks_records,
        'total_marks': total_marks,
        'subject_count': subject_count,
        'total_percentage': round(total_percentage, 2),
    }

    # Render the HTML template
    template = get_template('results/report_card_pdf.html')
    html_string = template.render(context)

    # Convert HTML to PDF
    response = HttpResponse(content_type='application/pdf')
    response['Content-Disposition'] = (
        f'attachment; filename="report_card_{student.roll_number}.pdf"'
    )

    # Generate PDF using xhtml2pdf
    pdf_buffer = io.BytesIO()
    pisa_status = pisa.CreatePDF(html_string, dest=response)

    if pisa_status.err:
        return HttpResponse(
            'An error occurred while generating the PDF.',
            status=500
        )

    return response
