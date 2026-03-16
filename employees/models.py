from django.conf import settings
from django.db import models


class EmployeeProfile(models.Model):
	class Role(models.TextChoices):
		ADMIN = "admin", "Admin"
		SALES = "sales_manager", "Sales Manager"
		MARKETING = "marketing_manager", "Marketing Manager"
		DEVELOPER = "developer", "Developer"
		FINANCE = "finance_manager", "Finance Manager"

	user = models.OneToOneField(settings.AUTH_USER_MODEL, on_delete=models.CASCADE, related_name="employee_profile")
	full_name = models.CharField(max_length=255)
	position = models.CharField(max_length=255, blank=True)
	telegram_id = models.CharField(max_length=64, blank=True)
	role = models.CharField(max_length=30, choices=Role.choices, default=Role.DEVELOPER)
	monthly_kpi = models.DecimalField(max_digits=6, decimal_places=2, default=0)
	completed_tasks = models.PositiveIntegerField(default=0)
	updated_at = models.DateTimeField(auto_now=True)

	def __str__(self):
		return self.full_name
