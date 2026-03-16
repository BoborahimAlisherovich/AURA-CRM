from django.contrib import admin

from startups.models import StartupIdea


@admin.register(StartupIdea)
class StartupIdeaAdmin(admin.ModelAdmin):
	list_display = ("name", "status", "target_audience", "created_at")
	list_filter = ("status",)

# Register your models here.
