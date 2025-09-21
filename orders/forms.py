from django import forms
from .models import Order
from customers.models import Customer
from lorries.models import Lorry
from drivers.models import Driver

class OrderForm(forms.ModelForm):
    class Meta:
        model = Order
        fields = [
            'customer',
            'lorry',
            'driver',
            'material_type',
            'quantity',
            'unit_price',
            'delivery_address',
            'status',
            'delivery_date',
            'notes'
        ]
        widgets = {
            'delivery_date': forms.DateTimeInput(attrs={'type': 'datetime-local'}),
            'notes': forms.Textarea(attrs={'rows': 3}),
        }

    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)
        # Filter active customers, available lorries and drivers
        self.fields['customer'].queryset = Customer.objects.filter(is_active=True)
        self.fields['lorry'].queryset = Lorry.objects.filter(is_active=True, status='available')
        self.fields['driver'].queryset = Driver.objects.filter(is_active=True, status='available')
        
        # Add Bootstrap classes
        for field in self.fields:
            self.fields[field].widget.attrs.update({'class': 'form-control'})
            
    def clean(self):
        cleaned_data = super().clean()
        lorry = cleaned_data.get('lorry')
        driver = cleaned_data.get('driver')
        quantity = cleaned_data.get('quantity')
        
        if lorry and quantity:
            if quantity > lorry.capacity:
                raise forms.ValidationError(
                    f"Order quantity ({quantity} tons) exceeds lorry capacity ({lorry.capacity} tons)"
                )
        
        if driver and driver.assigned_lorry and driver.assigned_lorry != lorry:
            raise forms.ValidationError(
                f"Driver {driver.name} is already assigned to lorry {driver.assigned_lorry.plate_number}"
            )
        
        return cleaned_data
