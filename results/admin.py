from django.contrib import admin
from .models import Marks


@admin.register(Marks)
class MarksAdmin(admin.ModelAdmin):
    """Admin configuration for the Marks model."""
    list_display = ('student', 'subject', 'marks', 'grade')
    list_filter = ('grade', 'subject')
    search_fields = (
        'student__name',
        'student__roll_number',
        'subject__subject_name',
        'subject__subject_code',
    )
    list_per_page = 25
