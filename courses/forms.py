from django import forms
from .models import Course


class CourseForm(forms.ModelForm):
    """Form for creating and updating Course instances with Bootstrap styling."""
    class Meta:
        model = Course
        fields = ['course_name', 'course_code', 'duration']
        widgets = {
            'course_name': forms.TextInput(attrs={
                'class': 'form-control',
                'placeholder': 'Course Name',
            }),
            'course_code': forms.TextInput(attrs={
                'class': 'form-control',
                'placeholder': 'Course Code',
            }),
            'duration': forms.TextInput(attrs={
                'class': 'form-control',
                'placeholder': 'e.g., 4 Years',
            }),
        }
