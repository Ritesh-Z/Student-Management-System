from django.shortcuts import render, redirect, get_object_or_404
from django.contrib.auth.decorators import login_required
from django.contrib import messages
from django.core.paginator import Paginator
from django.db.models import Q

from accounts.decorators import admin_required
from courses.models import Course
from .models import Student
from .forms import StudentForm


@login_required
def student_list(request):
    """
    Display a paginated list of students with search and filter capabilities.
    
    GET parameters:
        - search: Filter by student name or roll number (partial match).
        - course: Filter by course ID.
        - semester: Filter by semester number.
    """
    students = Student.objects.select_related('course').all()

    # --- Search ---
    search_query = request.GET.get('search', '').strip()
    if search_query:
        students = students.filter(
            Q(name__icontains=search_query) | Q(roll_number__icontains=search_query)
        )

    # --- Filter by course ---
    course_filter = request.GET.get('course', '').strip()
    if course_filter:
        students = students.filter(course_id=course_filter)

    # --- Filter by semester ---
    semester_filter = request.GET.get('semester', '').strip()
    if semester_filter:
        students = students.filter(semester=semester_filter)

    # --- Pagination (10 per page) ---
    paginator = Paginator(students, 10)
    page_number = request.GET.get('page')
    page_obj = paginator.get_page(page_number)

    # Context for filter dropdowns
    courses = Course.objects.all()
    semester_choices = Student.SEMESTER_CHOICES

    context = {
        'students': page_obj,
        'page_obj': page_obj,
        'courses': courses,
        'semester_choices': semester_choices,
        'search_query': search_query,
        'course_filter': course_filter,
        'semester_filter': semester_filter,
    }
    return render(request, 'students/student_list.html', context)


@login_required
@admin_required
def student_create(request):
    """Handle creation of a new student record."""
    if request.method == 'POST':
        form = StudentForm(request.POST, request.FILES)
        if form.is_valid():
            form.save()
            messages.success(request, 'Student created successfully.')
            return redirect('student_list')
    else:
        form = StudentForm()
    return render(request, 'students/student_form.html', {'form': form, 'title': 'Add Student'})


@login_required
@admin_required
def student_update(request, pk):
    """Handle updating an existing student record."""
    student = get_object_or_404(Student, pk=pk)
    if request.method == 'POST':
        form = StudentForm(request.POST, request.FILES, instance=student)
        if form.is_valid():
            form.save()
            messages.success(request, 'Student updated successfully.')
            return redirect('student_list')
    else:
        form = StudentForm(instance=student)
    return render(request, 'students/student_form.html', {'form': form, 'title': 'Edit Student'})


@login_required
@admin_required
def student_delete(request, pk):
    """Handle deletion of a student record with confirmation."""
    student = get_object_or_404(Student, pk=pk)
    if request.method == 'POST':
        student.delete()
        messages.success(request, 'Student deleted successfully.')
        return redirect('student_list')
    return render(request, 'students/student_confirm_delete.html', {'student': student})


@login_required
def student_detail(request, pk):
    """Display detailed information about a specific student."""
    student = get_object_or_404(Student.objects.select_related('course', 'user'), pk=pk)
    return render(request, 'students/student_detail.html', {'student': student})
