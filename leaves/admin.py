from django.contrib import admin

# Register your models here.
from django.contrib import admin
from .models import EmployeeProfile, LeaveRequest

@admin.register(EmployeeProfile)
class EmployeeProfileAdmin(admin.ModelAdmin):
    list_display = ("user", "is_manager")
    list_editable = ("is_manager",)

@admin.register(LeaveRequest)
class LeaveRequestAdmin(admin.ModelAdmin):
    list_display = ("id", "employee", "start_date", "end_date", "status", "created_at")
    list_filter = ("status",)
