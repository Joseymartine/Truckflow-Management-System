from django.contrib import admin
from .models import Lorry

@admin.register(Lorry)
class LorryAdmin(admin.ModelAdmin):
    list_display = ('plate_number', 'capacity', 'status', 'created_at')
    list_filter = ('status', 'is_active')
    search_fields = ('plate_number',)
    list_editable = ('status',)
    date_hierarchy = 'created_at'
    list_per_page = 20
