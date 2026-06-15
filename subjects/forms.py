from django import forms
from .models import Subject


class SubjectForm(forms.ModelForm):
    """Form for creating and updating Subject instances with Bootstrap styling."""
    class Meta:
        model = Subject
        fields = ['subject_name', 'subject_code', 'course', 'semester', 'teacher']
        widgets = {
            'subject_name': forms.TextInput(attrs={
                'class': 'form-control',
                'placeholder': 'Subject Name',
            }),
            'subject_code': forms.TextInput(attrs={
                'class': 'form-control',
                'placeholder': 'Subject Code',
            }),
            'course': forms.Select(attrs={
                'class': 'form-select',
            }),
            'semester': forms.Select(attrs={
                'class': 'form-select',
            }),
            'teacher': forms.Select(attrs={
                'class': 'form-select',
            }),
        }
