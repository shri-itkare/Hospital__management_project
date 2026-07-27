from django.contrib import admin
from .models import StaffMember


@admin.register(StaffMember)
class StaffAdmin(admin.ModelAdmin):
    list_display = ('staff_id', 'full_name', 'designation', 'shift', 'phone_number', 'is_active')
    list_filter = ('designation', 'shift', 'is_active')
    search_fields = ('staff_id', 'first_name', 'last_name', 'phone_number')
