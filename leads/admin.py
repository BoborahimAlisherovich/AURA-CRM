from django.contrib import admin

from leads.models import Lead


@admin.register(Lead)
class LeadAdmin(admin.ModelAdmin):
	list_display = ("client_name", "stage", "owner", "estimated_budget", "created_at")
	list_filter = ("stage",)

# Register your models here.
