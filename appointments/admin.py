from django.contrib import admin
from .models import Appointment, Package


@admin.register(Package)
class PackageAdmin(admin.ModelAdmin):
    list_display = ('name', 'pax', 'price', 'is_active', 'created_at')
    list_filter = ('is_active',)
    search_fields = ('name',)
    ordering = ('-created_at',)


@admin.register(Appointment)
class AppointmentAdmin(admin.ModelAdmin):
    list_display = (
        'customer',
        'package',
        'event_date',
        'status',
        'total_price',
        'created_at',
    )
    list_filter = ('status', 'event_date')
    search_fields = ('customer__username', 'event_location')
    ordering = ('-created_at',)
