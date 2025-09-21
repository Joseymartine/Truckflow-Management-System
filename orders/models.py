from django.db import models
from django.core.validators import MinValueValidator
from decimal import Decimal

class Order(models.Model):
    ORDER_STATUS = [
        ('pending', 'Pending'),
        ('assigned', 'Assigned'),
        ('in_transit', 'In Transit'),
        ('delivered', 'Delivered'),
        ('cancelled', 'Cancelled')
    ]

    MATERIAL_TYPES = [
        ('sand', 'Sand'),
        ('stone', 'Stone'),
        ('mixed', 'Mixed')
    ]

    customer = models.ForeignKey(
        'customers.Customer',
        on_delete=models.PROTECT,
        related_name='orders',
        verbose_name="Customer"
    )
    lorry = models.ForeignKey(
        'lorries.Lorry',
        on_delete=models.PROTECT,
        related_name='orders',
        verbose_name="Assigned Lorry"
    )
    driver = models.ForeignKey(
        'drivers.Driver',
        on_delete=models.PROTECT,
        related_name='orders',
        verbose_name="Assigned Driver"
    )
    material_type = models.CharField(
        max_length=10,
        choices=MATERIAL_TYPES,
        verbose_name="Material Type"
    )
    quantity = models.DecimalField(
        max_digits=10,
        decimal_places=2,
        validators=[MinValueValidator(Decimal('0.01'))],
        verbose_name="Quantity (Tons)"
    )
    unit_price = models.DecimalField(
        max_digits=10,
        decimal_places=2,
        validators=[MinValueValidator(Decimal('0.01'))],
        verbose_name="Unit Price"
    )
    total_price = models.DecimalField(
        max_digits=12,
        decimal_places=2,
        validators=[MinValueValidator(Decimal('0.01'))],
        verbose_name="Total Price"
    )
    delivery_address = models.TextField(verbose_name="Delivery Address")
    status = models.CharField(
        max_length=20,
        choices=ORDER_STATUS,
        default='pending',
        verbose_name="Order Status"
    )
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)
    delivery_date = models.DateTimeField(null=True, blank=True)
    notes = models.TextField(blank=True, null=True, verbose_name="Additional Notes")

    class Meta:
        verbose_name = "Order"
        verbose_name_plural = "Orders"
        ordering = ['-created_at']

    def __str__(self):
        return f"Order #{self.id} - {self.customer.name} ({self.get_status_display()})"

    def save(self, *args, **kwargs):
        # Calculate total price before saving
        if self.quantity and self.unit_price:
            self.total_price = self.quantity * self.unit_price
        super().save(*args, **kwargs)

    def get_payment_status(self):
        """Check if the order has been fully paid"""
        total_paid = sum(payment.amount for payment in self.payments.all())
        return {
            'total_paid': total_paid,
            'remaining': self.total_price - total_paid,
            'is_fully_paid': total_paid >= self.total_price
        }
