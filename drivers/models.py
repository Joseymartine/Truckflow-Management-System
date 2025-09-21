from django.db import models
from django.core.validators import RegexValidator

class Driver(models.Model):
    DRIVER_STATUS = [
        ('available', 'Available'),
        ('on_duty', 'On Duty'),
        ('off_duty', 'Off Duty'),
        ('leave', 'On Leave'),
        ('inactive', 'Inactive')
    ]

    name = models.CharField(max_length=100, verbose_name="Driver Name")
    license_number = models.CharField(
        max_length=20,
        unique=True,
        verbose_name="License Number"
    )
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
    status = models.CharField(
        max_length=20,
        choices=DRIVER_STATUS,
        default='available',
        verbose_name="Current Status"
    )
    assigned_lorry = models.ForeignKey(
        'lorries.Lorry',
        on_delete=models.SET_NULL,
        null=True,
        blank=True,
        related_name='drivers',
        verbose_name="Assigned Lorry"
    )
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)
    is_active = models.BooleanField(default=True)
    notes = models.TextField(blank=True, null=True, verbose_name="Additional Notes")

    class Meta:
        verbose_name = "Driver"
        verbose_name_plural = "Drivers"
        ordering = ['name']

    def __str__(self):
        return f"{self.name} ({self.license_number})"

    def is_available(self):
        return self.status == 'available' and self.is_active

    def get_completed_deliveries(self):
        """Get the count of completed deliveries by this driver"""
        return self.orders.filter(status='delivered').count()

    def assign_lorry(self, lorry):
        """Assign a lorry to this driver"""
        if self.assigned_lorry:
            self.assigned_lorry.status = 'available'
            self.assigned_lorry.save()
        
        self.assigned_lorry = lorry
        if lorry:
            lorry.status = 'assigned'
            lorry.save()
        self.save()
