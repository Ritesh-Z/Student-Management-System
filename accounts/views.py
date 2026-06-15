"""
Views for the accounts app.

Handles user authentication (register, login, logout), role-based
dashboard redirection, profile management, and teacher CRUD operations.
"""

from django.shortcuts import render, redirect, get_object_or_404
from django.contrib.auth import login, authenticate, logout
from django.contrib.auth.decorators import login_required
from django.contrib import messages
from .forms import RegisterForm, LoginForm, ProfileForm, TeacherForm
from .models import Profile, Teacher
from .decorators import admin_required
from students.models import Student
from courses.models import Course
from subjects.models import Subject


# -------------------- Authentication Views --------------------

def register_view(request):
    """Handle user registration with role selection."""
    if request.method == 'POST':
        form = RegisterForm(request.POST)
        if form.is_valid():
            user = form.save()
            # Update profile role from the form's role field
            user.profile.role = form.cleaned_data.get('role')
            user.profile.save()
            messages.success(request, 'Registration successful! Please login.')
            return redirect('login')
        else:
            messages.error(request, 'Please correct the errors below.')
    else:
        form = RegisterForm()
    return render(request, 'accounts/register.html', {'form': form})


def login_view(request):
    """Handle user login with credential validation."""
    if request.method == 'POST':
        form = LoginForm(request, data=request.POST)
        if form.is_valid():
            username = form.cleaned_data.get('username')
            password = form.cleaned_data.get('password')
            user = authenticate(username=username, password=password)
            if user is not None:
                login(request, user)
                messages.success(request, f'Welcome back, {user.get_full_name() or user.username}!')
                return redirect('redirect_after_login')
            else:
                messages.error(request, 'Invalid username or password.')
        else:
            messages.error(request, 'Invalid username or password.')
    else:
        form = LoginForm()
    return render(request, 'accounts/login.html', {'form': form})


def logout_view(request):
    """Log the user out and redirect to login page."""
    logout(request)
    messages.info(request, 'You have been logged out.')
    return redirect('login')


# -------------------- Dashboard & Redirect Views --------------------

@login_required
def redirect_after_login(request):
    """Redirect users to their role-specific dashboard after login."""
    if hasattr(request.user, 'profile'):
        role = request.user.profile.role
        if role == 'Admin':
            return redirect('admin_dashboard')
        elif role == 'Teacher':
            return redirect('teacher_dashboard')
        elif role == 'Student':
            return redirect('student_dashboard')
    return redirect('login')


@login_required
def admin_dashboard(request):
    """Admin dashboard displaying system-wide statistics and charts."""
    total_students = Student.objects.count()
    total_teachers = Teacher.objects.count()
    total_courses = Course.objects.count()
    total_subjects = Subject.objects.count()

    # Data for Chart.js visualizations
    courses = Course.objects.all()
    course_names = [c.course_name for c in courses]
    student_counts = [Student.objects.filter(course=c).count() for c in courses]

    context = {
        'total_students': total_students,
        'total_teachers': total_teachers,
        'total_courses': total_courses,
        'total_subjects': total_subjects,
        'course_names': course_names,
        'student_counts': student_counts,
    }
    return render(request, 'dashboard/admin_dashboard.html', context)


@login_required
def teacher_dashboard(request):
    """Teacher dashboard showing assigned subjects and class info."""
    teacher = None
    assigned_subjects = []
    if hasattr(request.user, 'teacher_profile'):
        teacher = request.user.teacher_profile
        assigned_subjects = Subject.objects.filter(teacher=teacher)
    context = {
        'teacher': teacher,
        'assigned_subjects': assigned_subjects,
    }
    return render(request, 'dashboard/teacher_dashboard.html', context)


@login_required
def student_dashboard(request):
    """Student dashboard showing personal attendance and results summary."""
    student = None
    if hasattr(request.user, 'student_profile'):
        student = request.user.student_profile
    context = {
        'student': student,
    }
    return render(request, 'dashboard/student_dashboard.html', context)


# -------------------- Profile View --------------------

@login_required
def profile_view(request):
    """View and update the current user's profile image."""
    if request.method == 'POST':
        form = ProfileForm(request.POST, request.FILES, instance=request.user.profile)
        if form.is_valid():
            form.save()
            messages.success(request, 'Profile updated successfully!')
            return redirect('profile')
    else:
        form = ProfileForm(instance=request.user.profile)
    return render(request, 'accounts/profile.html', {'form': form})


# -------------------- Teacher CRUD Views (Admin only) --------------------

@login_required
@admin_required
def teacher_list(request):
    """Display a list of all teachers. Admin access only."""
    teachers = Teacher.objects.all()
    return render(request, 'teachers/teacher_list.html', {'teachers': teachers})


@login_required
@admin_required
def teacher_create(request):
    """Create a new teacher record. Admin access only."""
    if request.method == 'POST':
        form = TeacherForm(request.POST)
        if form.is_valid():
            form.save()
            messages.success(request, 'Teacher added successfully!')
            return redirect('teacher_list')
    else:
        form = TeacherForm()
    return render(request, 'teachers/teacher_form.html', {'form': form, 'title': 'Add Teacher'})


@login_required
@admin_required
def teacher_update(request, pk):
    """Update an existing teacher record. Admin access only."""
    teacher = get_object_or_404(Teacher, pk=pk)
    if request.method == 'POST':
        form = TeacherForm(request.POST, instance=teacher)
        if form.is_valid():
            form.save()
            messages.success(request, 'Teacher updated successfully!')
            return redirect('teacher_list')
    else:
        form = TeacherForm(instance=teacher)
    return render(request, 'teachers/teacher_form.html', {'form': form, 'title': 'Update Teacher'})


@login_required
@admin_required
def teacher_delete(request, pk):
    """Delete a teacher record with confirmation. Admin access only."""
    teacher = get_object_or_404(Teacher, pk=pk)
    if request.method == 'POST':
        teacher.delete()
        messages.success(request, 'Teacher deleted successfully!')
        return redirect('teacher_list')
    return render(request, 'teachers/teacher_confirm_delete.html', {'teacher': teacher})


@login_required
def teacher_detail(request, pk):
    """View detailed information about a specific teacher."""
    teacher = get_object_or_404(Teacher, pk=pk)
    assigned_subjects = Subject.objects.filter(teacher=teacher)
    return render(request, 'teachers/teacher_detail.html', {
        'teacher': teacher,
        'assigned_subjects': assigned_subjects,
    })
