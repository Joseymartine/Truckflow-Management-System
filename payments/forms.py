from django import forms
from django.db import models
from .models import Payment
from orders.models import Order

class PaymentForm(forms.ModelForm):
    class Meta:
        model = Payment
        fields = [
            'order',
            'amount',
            'payment_method',
            'reference_number',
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
        
        # Only show orders with pending payments
        self.fields['order'].queryset = Order.objects.exclude(
            payments__status='confirmed',
            payments__amount__gte=models.F('total_price')
        )
    
    def clean(self):
        cleaned_data = super().clean()
        order = cleaned_data.get('order')
        amount = cleaned_data.get('amount')
        
        if order and amount:
            payment_status = order.get_payment_status()
            remaining = payment_status['remaining']
            
            if not self.instance.pk and amount > remaining:
                raise forms.ValidationError(
                    f'Payment amount (${amount}) exceeds remaining balance (${remaining})'
                )
        
        return cleaned_data
