from django.contrib import admin
from .models import Course


@admin.register(Course)
class CourseAdmin(admin.ModelAdmin):
    """Admin configuration for the Course model."""
    list_display = ('course_name', 'course_code', 'duration')
    search_fields = ('course_name', 'course_code')
