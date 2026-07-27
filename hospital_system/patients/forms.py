from django import forms
from .models import Patient


class PatientForm(forms.ModelForm):
    class Meta:
        model = Patient
        exclude = ['patient_id', 'registered_on']
        widgets = {
            'date_of_birth': forms.DateInput(attrs={'type': 'date'}),
            'address': forms.Textarea(attrs={'rows': 2}),
            'known_allergies': forms.Textarea(attrs={'rows': 2, 'placeholder': 'e.g. Penicillin, Peanuts'}),
            'chronic_conditions': forms.Textarea(attrs={'rows': 2, 'placeholder': 'e.g. Diabetes Type 2'}),
            'notes': forms.Textarea(attrs={'rows': 2}),
        }

    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)
        for field_name, field in self.fields.items():
            if isinstance(field.widget, (forms.CheckboxInput,)):
                field.widget.attrs['class'] = 'form-check-input'
            elif isinstance(field.widget, (forms.ClearableFileInput,)):
                field.widget.attrs['class'] = 'form-control'
            else:
                existing = field.widget.attrs.get('class', '')
                field.widget.attrs['class'] = (existing + ' form-control').strip()

    def clean_phone_number(self):
        phone = self.cleaned_data.get('phone_number', '')
        digits = ''.join(filter(str.isdigit, phone))
        if len(digits) < 7:
            raise forms.ValidationError('Please enter a valid phone number.')
        return phone
