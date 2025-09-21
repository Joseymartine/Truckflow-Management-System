from django.contrib import admin
from .models import Driver

@admin.register(Driver)
class DriverAdmin(admin.ModelAdmin):
    list_display = ('name', 'license_number', 'phone', 'status', 'assigned_lorry')
    list_filter = ('status',)
    search_fields = ('name', 'license_number', 'phone')
    list_editable = ('status',)
    autocomplete_fields = ['assigned_lorry']
    list_per_page = 20
