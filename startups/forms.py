from django import forms

from startups.models import StartupIdea


class StartupIdeaForm(forms.ModelForm):
    class Meta:
        model = StartupIdea
        fields = ["name", "problem", "solution", "target_audience", "monetization", "status"]
