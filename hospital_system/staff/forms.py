from django import forms
from .models import StaffMember


class StaffForm(forms.ModelForm):
    class Meta:
        model = StaffMember
        exclude = ['staff_id']
        widgets = {
            'address': forms.Textarea(attrs={'rows': 2}),
            'date_of_joining': forms.DateInput(attrs={'type': 'date'}),
        }

    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)
        for field_name, field in self.fields.items():
            if isinstance(field.widget, forms.CheckboxInput):
                field.widget.attrs['class'] = 'form-check-input'
            else:
                existing = field.widget.attrs.get('class', '')
                field.widget.attrs['class'] = (existing + ' form-control').strip()
