from django.contrib import admin
from .models import Payment

@admin.register(Payment)
class PaymentAdmin(admin.ModelAdmin):
    list_display = ('id', 'order', 'amount', 'payment_method', 'status', 'payment_date')
    list_filter = ('payment_method', 'status', 'payment_date')
    search_fields = ('id', 'order__id', 'order__customer__name', 'reference_number')
    date_hierarchy = 'payment_date'
    list_editable = ('status',)
    autocomplete_fields = ['order']
    list_per_page = 20
