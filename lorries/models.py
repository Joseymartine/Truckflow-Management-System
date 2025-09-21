from django.db import models

class Lorry(models.Model):
    LORRY_STATUS = [
        ('available', 'Available'),
        ('in_transit', 'In Transit'),
        ('maintenance', 'Under Maintenance'),
        ('inactive', 'Inactive')
    ]

    plate_number = models.CharField(max_length=20, unique=True, verbose_name="Plate Number")
    capacity = models.DecimalField(max_digits=10, decimal_places=2, verbose_name="Capacity (Tons)")
    status = models.CharField(
        max_length=20,
        choices=LORRY_STATUS,
        default='available',
        verbose_name="Current Status"
    )
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)
    is_active = models.BooleanField(default=True)
    notes = models.TextField(blank=True, null=True, verbose_name="Maintenance Notes")

    class Meta:
        verbose_name = "Lorry"
        verbose_name_plural = "Lorries"
        ordering = ['plate_number']

    def __str__(self):
        return f"{self.plate_number} ({self.get_status_display()})"

    def is_available(self):
        return self.status == 'available' and self.is_active

    def get_current_driver(self):
        """Get the currently assigned driver for this lorry"""
        try:
            return self.driver_set.get(is_active=True)
        except models.ObjectDoesNotExist:
            return None