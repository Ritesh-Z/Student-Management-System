from django import forms
from django.contrib.auth.models import User
from .models import Student


class StudentForm(forms.ModelForm):
    """Form for creating and updating Student instances with Bootstrap styling."""
    class Meta:
        model = Student
        fields = [
            'user', 'student_id', 'roll_number', 'name', 'email',
            'phone_number', 'address', 'date_of_birth', 'course',
            'semester', 'profile_picture',
        ]
        widgets = {
            'user': forms.Select(attrs={
                'class': 'form-select',
            }),
            'student_id': forms.TextInput(attrs={
                'class': 'form-control',
                'placeholder': 'Student ID',
            }),
            'roll_number': forms.TextInput(attrs={
                'class': 'form-control',
                'placeholder': 'Roll Number',
            }),
            'name': forms.TextInput(attrs={
                'class': 'form-control',
                'placeholder': 'Full Name',
            }),
            'email': forms.EmailInput(attrs={
                'class': 'form-control',
                'placeholder': 'Email',
            }),
            'phone_number': forms.TextInput(attrs={
                'class': 'form-control',
                'placeholder': 'Phone Number',
            }),
            'address': forms.Textarea(attrs={
                'class': 'form-control',
                'rows': 3,
                'placeholder': 'Address',
            }),
            'date_of_birth': forms.DateInput(attrs={
                'class': 'form-control',
                'type': 'date',
            }),
            'course': forms.Select(attrs={
                'class': 'form-select',
            }),
            'semester': forms.Select(attrs={
                'class': 'form-select',
            }),
            'profile_picture': forms.ClearableFileInput(attrs={
                'class': 'form-control',
            }),
        }

    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)
        # Make the user field optional — it can be linked later
        self.fields['user'].required = False
        self.fields['user'].queryset = User.objects.all()
        self.fields['user'].empty_label = '--- No linked user ---'
