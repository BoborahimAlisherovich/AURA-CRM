from django.conf import settings
from django.db import models


class FinanceEntry(models.Model):
	class EntryType(models.TextChoices):
		INCOME = "income", "Daromad"
		EXPENSE = "expense", "Xarajat"

	entry_type = models.CharField(max_length=10, choices=EntryType.choices)
	title = models.CharField(max_length=255)
	amount = models.DecimalField(max_digits=14, decimal_places=2)
	service_category = models.CharField(max_length=255, blank=True)
	date = models.DateField()
	notes = models.TextField(blank=True)
	created_by = models.ForeignKey(
		settings.AUTH_USER_MODEL,
		on_delete=models.SET_NULL,
		null=True,
		blank=True,
		related_name="finance_entries",
	)
	created_at = models.DateTimeField(auto_now_add=True)

	class Meta:
		ordering = ["-date", "-created_at"]

	def __str__(self):
		return f"{self.title} - {self.amount}"
