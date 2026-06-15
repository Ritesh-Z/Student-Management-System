from django import forms
from .models import Marks


class MarksForm(forms.ModelForm):
    """
    ModelForm for creating and updating student marks.
    Marks field is constrained between 0 and 100.
    """
    class Meta:
        model = Marks
        fields = ['student', 'subject', 'marks']
        widgets = {
            'student': forms.Select(attrs={'class': 'form-select'}),
            'subject': forms.Select(attrs={'class': 'form-select'}),
            'marks': forms.NumberInput(attrs={
                'class': 'form-control',
                'min': 0,
                'max': 100,
                'placeholder': 'Enter Marks'
            }),
        }
