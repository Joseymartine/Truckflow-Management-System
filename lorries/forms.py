from django import forms
from .models import Lorry

class LorryForm(forms.ModelForm):
    class Meta:
        model = Lorry
        fields = [
            'plate_number',
            'capacity',
            'status',
            'notes'
        ]
        widgets = {
            'notes': forms.Textarea(attrs={'rows': 3}),
        }
    
    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)
        # Add Bootstrap classes
        for field in self.fields:
            self.fields[field].widget.attrs.update({'class': 'form-control'})
        
    def clean_plate_number(self):
        """Ensure plate number is unique and properly formatted"""
        plate_number = self.cleaned_data.get('plate_number')
        if plate_number:
            # Convert to uppercase
            plate_number = plate_number.upper()
            # Check if another lorry has this plate number (excluding current instance in case of edit)
            if Lorry.objects.filter(plate_number=plate_number).exclude(pk=self.instance.pk).exists():
                raise forms.ValidationError('A lorry with this plate number already exists.')
        return plate_number
