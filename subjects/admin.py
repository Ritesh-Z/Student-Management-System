from django.contrib import admin
from .models import Subject


@admin.register(Subject)
class SubjectAdmin(admin.ModelAdmin):
    """Admin configuration for the Subject model."""
    list_display = ('subject_name', 'subject_code', 'course', 'semester', 'teacher')
    list_filter = ('course', 'semester')
    search_fields = ('subject_name', 'subject_code')
