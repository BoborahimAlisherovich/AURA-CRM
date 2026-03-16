from django.contrib import admin

from employees.models import EmployeeProfile


@admin.register(EmployeeProfile)
class EmployeeProfileAdmin(admin.ModelAdmin):
	list_display = ("full_name", "position", "role", "monthly_kpi", "completed_tasks")
	list_filter = ("role",)

# Register your models here.
