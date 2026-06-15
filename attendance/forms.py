from django import forms
from courses.models import Course
from subjects.models import Subject


class AttendanceFilterForm(forms.Form):
    """
    Form used by teachers to select a course, subject, and date
    before taking or viewing attendance records.
    """
    course = forms.ModelChoiceField(
        queryset=Course.objects.all(),
        widget=forms.Select(attrs={'class': 'form-select'}),
        required=True,
        empty_label='-- Select Course --',
        help_text='Select the course to filter students'
    )
    subject = forms.ModelChoiceField(
        queryset=Subject.objects.all(),
        widget=forms.Select(attrs={'class': 'form-select'}),
        required=True,
        empty_label='-- Select Subject --',
        help_text='Select the subject for attendance'
    )
    date = forms.DateField(
        widget=forms.DateInput(attrs={
            'class': 'form-control',
            'type': 'date'
        }),
        required=True,
        help_text='Select the date of the lecture'
    )
