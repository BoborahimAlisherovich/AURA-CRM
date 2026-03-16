from django import forms

from clients.models import Client


class ClientForm(forms.ModelForm):
    class Meta:
        model = Client
        fields = [
            "company_or_name",
            "phone",
            "email",
            "telegram",
            "marketing_source",
            "service_taken",
            "project_price",
            "status",
            "notes",
            "attachment",
            "manager",
        ]
