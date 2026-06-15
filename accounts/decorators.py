"""
Custom decorators for role-based access control.

Provides decorators that restrict view access based on the user's
Profile role. Use these on views that should only be accessible
to specific roles (Admin, Teacher, Student).
"""

from django.http import HttpResponseForbidden
from django.shortcuts import redirect
from functools import wraps


def role_required(allowed_roles=[]):
    """
    Decorator factory that restricts access to users with specific roles.
    
    Args:
        allowed_roles (list): List of role strings that are permitted access.
                              e.g., ['Admin', 'Teacher']
    
    Returns:
        decorator: A decorator that checks the user's profile role.
    
    Usage:
        @role_required(['Admin', 'Teacher'])
        def my_view(request):
            ...
    """
    def decorator(view_func):
        @wraps(view_func)
        def wrapper(request, *args, **kwargs):
            if not request.user.is_authenticated:
                return redirect('login')
            if hasattr(request.user, 'profile') and request.user.profile.role in allowed_roles:
                return view_func(request, *args, **kwargs)
            return HttpResponseForbidden(
                '<h1>403 - Access Denied</h1>'
                '<p>You do not have permission to access this page.</p>'
            )
        return wrapper
    return decorator


def admin_required(view_func):
    """Restrict access to Admin users only."""
    return role_required(['Admin'])(view_func)


def teacher_required(view_func):
    """Restrict access to Admin and Teacher users."""
    return role_required(['Admin', 'Teacher'])(view_func)


def student_required(view_func):
    """Restrict access to Admin and Student users."""
    return role_required(['Admin', 'Student'])(view_func)
