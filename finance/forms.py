from django import forms

from finance.models import FinanceEntry


class FinanceEntryForm(forms.ModelForm):
    class Meta:
        model = FinanceEntry
        fields = ["entry_type", "title", "amount", "service_category", "date", "notes"]
        widgets = {
            "date": forms.DateInput(attrs={"type": "date"}),
        }
