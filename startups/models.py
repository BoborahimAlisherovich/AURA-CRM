from django.db import models


class StartupIdea(models.Model):
	class Status(models.TextChoices):
		IDEA = "idea", "Idea"
		MVP = "mvp", "MVP"
		LAUNCH = "launch", "Launch"
		SCALE = "scale", "Scale"

	name = models.CharField(max_length=255)
	problem = models.TextField()
	solution = models.TextField()
	target_audience = models.CharField(max_length=255)
	monetization = models.CharField(max_length=255)
	status = models.CharField(max_length=20, choices=Status.choices, default=Status.IDEA)
	created_at = models.DateTimeField(auto_now_add=True)
	updated_at = models.DateTimeField(auto_now=True)

	class Meta:
		ordering = ["-created_at"]

	def __str__(self):
		return self.name
