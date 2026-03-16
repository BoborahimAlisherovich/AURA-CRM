from django import forms

from tasks.models import Task


class TaskForm(forms.ModelForm):
    class Meta:
        model = Task
        fields = [
            "project",
            "title",
            "description",
            "task_type",
            "deadline",
            "priority",
            "assigned_to",
            "status",
            "quality_score",
            "activity_score",
            "impact_score",
        ]
        widgets = {
            "deadline": forms.DateTimeInput(attrs={"type": "datetime-local"}),
        }
