from django.contrib import admin
from .models import Appointment


@admin.register(Appointment)
class AppointmentAdmin(admin.ModelAdmin):
    list_display = ('appointment_number', 'patient', 'doctor', 'appointment_date', 'appointment_time', 'status', 'is_paid')
    list_filter = ('status', 'appointment_type', 'is_paid')
    search_fields = ('appointment_number', 'patient__first_name', 'doctor__first_name')
