from django.contrib import admin
from .models import Department, Doctor, Appointment

@admin.register(Department)
class DepartmentAdmin(admin.ModelAdmin):
    list_display = ('name',)
    search_fields = ('name',)

@admin.register(Doctor)
class DoctorAdmin(admin.ModelAdmin):
    list_display = ('name', 'department', 'is_online_available', 'is_physical_available', 'start_time', 'end_time')
    list_filter = ('department', 'is_online_available', 'is_physical_available')
    search_fields = ('name', 'department__name')

@admin.register(Appointment)
class AppointmentAdmin(admin.ModelAdmin):
    list_display = ('user', 'doctor', 'date', 'time', 'status', 'appointment_type')
    list_filter = ('status', 'date', 'appointment_type', 'department')
    search_fields = ('user__username', 'doctor__name', 'location')
    date_hierarchy = 'date'
