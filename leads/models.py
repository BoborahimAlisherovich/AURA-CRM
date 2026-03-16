from django.conf import settings
from django.db import models


class Lead(models.Model):
	class Stage(models.TextChoices):
		NEW = "new", "Yangi lead"
		CONTACTED = "contacted", "Aloqa qilindi"
		PROPOSAL = "proposal", "Taklif yuborildi"
		NEGOTIATION = "negotiation", "Muzokara"
		CONTRACT = "contract", "Shartnoma"
		PAID = "paid", "Tolov qilindi"

	client_name = models.CharField(max_length=255)
	phone = models.CharField(max_length=50, blank=True)
	email = models.EmailField(blank=True)
	source = models.CharField(max_length=255, blank=True)
	interested_service = models.CharField(max_length=255, blank=True)
	estimated_budget = models.DecimalField(max_digits=14, decimal_places=2, default=0)
	stage = models.CharField(max_length=20, choices=Stage.choices, default=Stage.NEW)
	owner = models.ForeignKey(
		settings.AUTH_USER_MODEL,
		on_delete=models.SET_NULL,
		null=True,
		blank=True,
		related_name="owned_leads",
	)
	notes = models.TextField(blank=True)
	created_at = models.DateTimeField(auto_now_add=True)
	updated_at = models.DateTimeField(auto_now=True)

	class Meta:
		ordering = ["-created_at"]

	def __str__(self):
		return f"{self.client_name} ({self.get_stage_display()})"
