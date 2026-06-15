"""
Admin configuration for the accounts app.

Registers Profile and Teacher models with the Django admin site,
providing list displays, filters, and search capabilities.
"""

from django.contrib import admin
from .models import Profile, Teacher


@admin.register(Profile)
class ProfileAdmin(admin.ModelAdmin):
    """Admin interface for user Profile management."""
    list_display = ('user', 'role')
    list_filter = ('role',)
    search_fields = ('user__username', 'user__email')


@admin.register(Teacher)
class TeacherAdmin(admin.ModelAdmin):
    """Admin interface for Teacher management."""
    list_display = ('teacher_id', 'name', 'email', 'phone', 'qualification')
    search_fields = ('name', 'email', 'teacher_id')
