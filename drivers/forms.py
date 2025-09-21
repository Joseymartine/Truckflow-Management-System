from django import forms
from .models import Driver

class DriverForm(forms.ModelForm):
    class Meta:
        model = Driver
        fields = [
            'name',
            'license_number',
            'phone',
            'address',
            'status',
            'assigned_lorry',
            'notes'
        ]
        widgets = {
            'address': forms.Textarea(attrs={'rows': 3}),
            'notes': forms.Textarea(attrs={'rows': 3}),
        }
    
    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)
        # Add Bootstrap classes
        for field in self.fields:
            self.fields[field].widget.attrs.update({'class': 'form-control'})
        
        # Only show active lorries in the dropdown
        self.fields['assigned_lorry'].queryset = self.fields['assigned_lorry'].queryset.filter(is_active=True)
