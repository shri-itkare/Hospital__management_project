from django.contrib import admin
from .models import Doctor, Department


@admin.register(Department)
class DepartmentAdmin(admin.ModelAdmin):
    list_display = ('name',)
    search_fields = ('name',)


@admin.register(Doctor)
class DoctorAdmin(admin.ModelAdmin):
    list_display = ('doctor_id', 'full_name', 'department', 'specialization', 'availability_status', 'is_active')
    list_filter = ('department', 'availability_status', 'is_active')
    search_fields = ('doctor_id', 'first_name', 'last_name', 'specialization')
