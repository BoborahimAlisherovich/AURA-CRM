from django.contrib import admin

from projects.models import Project


@admin.register(Project)
class ProjectAdmin(admin.ModelAdmin):
	list_display = ("name", "client", "status", "progress", "start_date", "end_date")
	list_filter = ("status",)

# Register your models here.
