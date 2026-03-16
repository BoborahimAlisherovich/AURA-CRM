from django.conf import settings
from django.db import models


class Client(models.Model):
	class Status(models.TextChoices):
		NEW = "new", "Yangi"
		IN_PROGRESS = "in_progress", "Jarayonda"
		DONE = "done", "Tugagan"
		CANCELED = "canceled", "Bekor qilingan"

	company_or_name = models.CharField(max_length=255)
	phone = models.CharField(max_length=50, blank=True)
	email = models.EmailField(blank=True)
	telegram = models.CharField(max_length=255, blank=True)
	marketing_source = models.CharField(max_length=255, blank=True)
	service_taken = models.CharField(max_length=255)
	project_price = models.DecimalField(max_digits=14, decimal_places=2, default=0)
	status = models.CharField(max_length=20, choices=Status.choices, default=Status.NEW)
	notes = models.TextField(blank=True)
	attachment = models.FileField(upload_to="client_files/", blank=True, null=True)
	manager = models.ForeignKey(
		settings.AUTH_USER_MODEL,
		on_delete=models.SET_NULL,
		null=True,
		blank=True,
		related_name="managed_clients",
	)
	created_at = models.DateTimeField(auto_now_add=True)
	updated_at = models.DateTimeField(auto_now=True)

	class Meta:
		ordering = ["-created_at"]

	def __str__(self):
		return self.company_or_name
