from django.contrib import admin
from .models import Attendance


@admin.register(Attendance)
class AttendanceAdmin(admin.ModelAdmin):
    """Admin configuration for the Attendance model."""
    list_display = ('student', 'subject', 'date', 'status')
    list_filter = ('status', 'date', 'subject')
    search_fields = (
        'student__name',
        'student__roll_number',
        'subject__subject_name',
        'subject__subject_code',
    )
    list_per_page = 25
    date_hierarchy = 'date'
