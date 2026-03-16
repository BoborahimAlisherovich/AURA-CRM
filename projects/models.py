from django.conf import settings
from django.db import models

from clients.models import Client


class Project(models.Model):
	class Status(models.TextChoices):
		NEW = "new", "Yangi"
		ACTIVE = "active", "Aktiv"
		DONE = "done", "Tugagan"
		ON_HOLD = "on_hold", "Kutilmoqda"

	name = models.CharField(max_length=255)
	client = models.ForeignKey(Client, on_delete=models.CASCADE, related_name="projects")
	start_date = models.DateField()
	end_date = models.DateField(null=True, blank=True)
	developer = models.ForeignKey(
		settings.AUTH_USER_MODEL,
		on_delete=models.SET_NULL,
		null=True,
		blank=True,
		related_name="developer_projects",
	)
	designer = models.ForeignKey(
		settings.AUTH_USER_MODEL,
		on_delete=models.SET_NULL,
		null=True,
		blank=True,
		related_name="designer_projects",
	)
	marketing = models.ForeignKey(
		settings.AUTH_USER_MODEL,
		on_delete=models.SET_NULL,
		null=True,
		blank=True,
		related_name="marketing_projects",
	)
	progress = models.PositiveIntegerField(default=0)
	status = models.CharField(max_length=20, choices=Status.choices, default=Status.NEW)
	created_at = models.DateTimeField(auto_now_add=True)
	updated_at = models.DateTimeField(auto_now=True)

	class Meta:
		ordering = ["-created_at"]

	def __str__(self):
		return self.name
