from django.contrib import admin

from finance.models import FinanceEntry


@admin.register(FinanceEntry)
class FinanceEntryAdmin(admin.ModelAdmin):
	list_display = ("title", "entry_type", "amount", "date", "service_category")
	list_filter = ("entry_type", "date")

# Register your models here.
