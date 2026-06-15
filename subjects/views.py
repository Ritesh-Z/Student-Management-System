from django.shortcuts import render, redirect, get_object_or_404
from django.contrib.auth.decorators import login_required
from django.contrib import messages

from accounts.decorators import admin_required
from .models import Subject
from .forms import SubjectForm


@login_required
@admin_required
def subject_list(request):
    """Display a list of all subjects with related course and teacher data."""
    subjects = Subject.objects.select_related('course', 'teacher').all()
    return render(request, 'subjects/subject_list.html', {'subjects': subjects})


@login_required
@admin_required
def subject_create(request):
    """Handle creation of a new subject."""
    if request.method == 'POST':
        form = SubjectForm(request.POST)
        if form.is_valid():
            form.save()
            messages.success(request, 'Subject created successfully.')
            return redirect('subject_list')
    else:
        form = SubjectForm()
    return render(request, 'subjects/subject_form.html', {'form': form, 'title': 'Add Subject'})


@login_required
@admin_required
def subject_update(request, pk):
    """Handle updating an existing subject."""
    subject = get_object_or_404(Subject, pk=pk)
    if request.method == 'POST':
        form = SubjectForm(request.POST, instance=subject)
        if form.is_valid():
            form.save()
            messages.success(request, 'Subject updated successfully.')
            return redirect('subject_list')
    else:
        form = SubjectForm(instance=subject)
    return render(request, 'subjects/subject_form.html', {'form': form, 'title': 'Edit Subject'})


@login_required
@admin_required
def subject_delete(request, pk):
    """Handle deletion of a subject with confirmation."""
    subject = get_object_or_404(Subject, pk=pk)
    if request.method == 'POST':
        subject.delete()
        messages.success(request, 'Subject deleted successfully.')
        return redirect('subject_list')
    return render(request, 'subjects/subject_confirm_delete.html', {'subject': subject})
