from django.db import models
from django.core.validators import MinValueValidator
from decimal import Decimal

class Payment(models.Model):
    PAYMENT_METHODS = [
        ('cash', 'Cash'),
        ('bank_transfer', 'Bank Transfer'),
        ('mobile_money', 'Mobile Money'),
        ('cheque', 'Cheque'),
        ('other', 'Other')
    ]

    PAYMENT_STATUS = [
        ('pending', 'Pending'),
        ('confirmed', 'Confirmed'),
        ('failed', 'Failed'),
        ('cancelled', 'Cancelled')
    ]

    order = models.ForeignKey(
        'orders.Order',
        on_delete=models.PROTECT,
        related_name='payments',
        verbose_name="Related Order"
    )
    amount = models.DecimalField(
        max_digits=12,
        decimal_places=2,
        validators=[MinValueValidator(Decimal('0.01'))],
        verbose_name="Payment Amount"
    )
    payment_method = models.CharField(
        max_length=20,
        choices=PAYMENT_METHODS,
        verbose_name="Payment Method"
    )
    status = models.CharField(
        max_length=20,
        choices=PAYMENT_STATUS,
        default='pending',
        verbose_name="Payment Status"
    )
    reference_number = models.CharField(
        max_length=50,
        blank=True,
        null=True,
        verbose_name="Reference Number"
    )
    payment_date = models.DateTimeField(auto_now_add=True)
    confirmed_at = models.DateTimeField(null=True, blank=True)
    notes = models.TextField(blank=True, null=True, verbose_name="Payment Notes")

    class Meta:
        verbose_name = "Payment"
        verbose_name_plural = "Payments"
        ordering = ['-payment_date']

    def __str__(self):
        return f"Payment #{self.id} - {self.order} - {self.amount}"

    def confirm_payment(self):
        """Confirm the payment and update status"""
        from django.utils import timezone
        self.status = 'confirmed'
        self.confirmed_at = timezone.now()
        self.save()

    def get_remaining_balance(self):
        """Calculate remaining balance for the order after this payment"""
        total_paid = self.order.payments.filter(
            status='confirmed',
            payment_date__lte=self.payment_date
        ).aggregate(models.Sum('amount'))['amount__sum'] or 0
        return self.order.total_price - total_paid
