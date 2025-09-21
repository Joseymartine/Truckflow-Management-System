from django.contrib import admin
from .models import Order

@admin.register(Order)
class OrderAdmin(admin.ModelAdmin):
    list_display = ('id', 'customer', 'lorry', 'status', 'created_at')
    list_filter = ('status', 'created_at')
    search_fields = ('id', 'customer__name')
    autocomplete_fields = ['customer', 'lorry']
    date_hierarchy = 'created_at'
    list_editable = ('status',)
    raw_id_fields = ('customer', 'lorry')
    list_per_page = 20
