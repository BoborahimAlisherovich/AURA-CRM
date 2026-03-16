from django import forms

from leads.models import Lead


class LeadForm(forms.ModelForm):
    class Meta:
        model = Lead
        fields = [
            "client_name",
            "phone",
            "email",
            "source",
            "interested_service",
            "estimated_budget",
            "stage",
            "owner",
            "notes",
        ]
