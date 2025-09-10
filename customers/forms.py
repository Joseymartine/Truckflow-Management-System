from django import forms
from .models import Customer

class CustomerRegistrationForm(forms.ModelForm):
    class Meta:
        model = Customer
        fields = ['name', 'phone', 'address', 'email']
        widgets = {
            'name': forms.TextInput(attrs={
                'class': 'form-control',
                'placeholder': 'Enter customer full name',
                'required': True
            }),
            'phone': forms.TextInput(attrs={
                'class': 'form-control',
                'placeholder': '+255XXXXXXXXX',
                'required': True
            }),
            'address': forms.Textarea(attrs={
                'class': 'form-control',
                'rows': 3,
                'placeholder': 'Enter customer address',
                'required': True
            }),
            'email': forms.EmailInput(attrs={
                'class': 'form-control',
                'placeholder': 'customer@example.com (optional)'
            })
        }

    def clean_phone(self):
        phone = self.cleaned_data.get('phone')
        if phone:
            # Remove spaces and format
            phone = phone.replace(' ', '').replace('-', '')
            
            # Check if phone already exists (excluding current instance if editing)
            existing_customer = Customer.objects.filter(phone=phone)
            if self.instance.pk:
                existing_customer = existing_customer.exclude(pk=self.instance.pk)
            
            if existing_customer.exists():
                raise forms.ValidationError("A customer with this phone number already exists.")
        
        return phone

    def clean_name(self):
        name = self.cleaned_data.get('name')
        if name:
            # Capitalize each word
            name = name.title().strip()
        return name