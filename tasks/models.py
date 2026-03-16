from django.conf import settings
from django.db import models

from projects.models import Project


class Task(models.Model):
	class TaskType(models.TextChoices):
		INDIVIDUAL = "individual", "Individual Task"
		GROUP = "group", "Group Task"
		GENERAL = "general", "General Task"

	class Priority(models.TextChoices):
		LOW = "low", "Past"
		MEDIUM = "medium", "Orta"
		HIGH = "high", "Yuqori"
		CRITICAL = "critical", "Kritik"

	class Status(models.TextChoices):
		NEW = "new", "Yangi"
		IN_PROGRESS = "in_progress", "Jarayonda"
		IN_REVIEW = "in_review", "Tekshiruvda"
		DONE = "done", "Tugallangan"
		RETURNED = "returned", "Qaytarilgan"

	project = models.ForeignKey(Project, on_delete=models.CASCADE, related_name="tasks", null=True, blank=True)
	title = models.CharField(max_length=255)
	description = models.TextField(blank=True)
	task_type = models.CharField(max_length=20, choices=TaskType.choices, default=TaskType.INDIVIDUAL)
	deadline = models.DateTimeField(null=True, blank=True)
	priority = models.CharField(max_length=20, choices=Priority.choices, default=Priority.MEDIUM)
	assigned_to = models.ManyToManyField(settings.AUTH_USER_MODEL, related_name="assigned_tasks", blank=True)
	status = models.CharField(max_length=20, choices=Status.choices, default=Status.NEW)
	quality_score = models.PositiveIntegerField(default=0)
	activity_score = models.PositiveIntegerField(default=0)
	impact_score = models.PositiveIntegerField(default=0)
	created_by = models.ForeignKey(
		settings.AUTH_USER_MODEL,
		on_delete=models.SET_NULL,
		null=True,
		blank=True,
		related_name="created_tasks",
	)
	created_at = models.DateTimeField(auto_now_add=True)
	updated_at = models.DateTimeField(auto_now=True)

	class Meta:
		ordering = ["-created_at"]

	def __str__(self):
		return self.title
