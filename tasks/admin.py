from django.contrib import admin

from tasks.models import Task


@admin.register(Task)
class TaskAdmin(admin.ModelAdmin):
	list_display = ("title", "task_type", "priority", "status", "deadline")
	list_filter = ("task_type", "priority", "status")

# Register your models here.
