from django.db import models
from django.core.validators import RegexValidator

class Customer(models.Model):
    name = models.CharField(max_length=100, verbose_name="Customer Name")
    phone = models.CharField(
        max_length=15, 
        unique=True,
        validators=[RegexValidator(
            regex=r'^\+?1?\d{9,15}$',
            message="Phone number must be entered in the format: '+999999999'. Up to 15 digits allowed."
        )],
        verbose_name="Phone Number"
    )
    address = models.TextField(verbose_name="Address")
    email = models.EmailField(blank=True, null=True, verbose_name="Email Address")
    created_at = models.DateTimeField(auto_now_add=True, verbose_name="Registration Date")
    updated_at = models.DateTimeField(auto_now=True)
    is_active = models.BooleanField(default=True, verbose_name="Active Status")

    class Meta:
        verbose_name = "Customer"
        verbose_name_plural = "Customers"
        ordering = ['-created_at']

    def __str__(self):
        return f"{self.name} - {self.phone}"

    def get_total_orders(self):
        """Return total number of orders for this customer"""
        return self.orders.count()

    def get_unpaid_amount(self):
        """Calculate total unpaid amount for this customer"""
        from django.db.models import Sum
        unpaid_orders = self.orders.filter(payments__isnull=True)
        total = unpaid_orders.aggregate(Sum('price'))['price__sum']
        return total or 0