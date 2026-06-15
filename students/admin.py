from django.contrib import admin
from .models import Student


@admin.register(Student)
class StudentAdmin(admin.ModelAdmin):
    """Admin configuration for the Student model."""
    list_display = ('student_id', 'roll_number', 'name', 'email', 'course', 'semester')
    list_filter = ('course', 'semester')
    search_fields = ('student_id', 'roll_number', 'name', 'email')
