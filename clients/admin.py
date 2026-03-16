from django.contrib import admin

from clients.models import Client


@admin.register(Client)
class ClientAdmin(admin.ModelAdmin):
	list_display = ("company_or_name", "service_taken", "status", "project_price", "manager")
	search_fields = ("company_or_name", "phone", "email")

# Register your models here.
