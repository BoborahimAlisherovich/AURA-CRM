from datetime import date

from django.contrib.auth.models import User
from django.db.models import Count, Q, Sum
from django.db.models.functions import TruncMonth

from clients.models import Client
from finance.models import FinanceEntry
from projects.models import Project
from tasks.models import Task


def get_dashboard_metrics():
    today = date.today()
    current_year = today.year

    monthly_income = (
        FinanceEntry.objects.filter(entry_type=FinanceEntry.EntryType.INCOME, date__year=current_year)
        .annotate(month=TruncMonth("date"))
        .values("month")
        .annotate(total=Sum("amount"))
        .order_by("month")
    )

    annual_income = (
        FinanceEntry.objects.filter(entry_type=FinanceEntry.EntryType.INCOME)
        .values("date__year")
        .annotate(total=Sum("amount"))
        .order_by("date__year")
    )

    top_employees = (
        User.objects.annotate(done_tasks=Count("assigned_tasks", filter=Q(assigned_tasks__status=Task.Status.DONE)))
        .order_by("-done_tasks")[:5]
    )

    kpi = {
        "deadline_performance": Task.objects.filter(status=Task.Status.DONE).count(),
        "task_quality": Task.objects.aggregate(total=Sum("quality_score"))["total"] or 0,
        "activity": Task.objects.aggregate(total=Sum("activity_score"))["total"] or 0,
        "project_impact": Task.objects.aggregate(total=Sum("impact_score"))["total"] or 0,
    }

    # Task Status Distribution
    task_statuses = list(Task.objects.values("status").annotate(count=Count("id")))
    status_map = dict(Task.Status.choices)
    task_status_chart = [{"label": status_map.get(x["status"], x["status"]), "value": x["count"]} for x in task_statuses]

    return {
        "total_clients": Client.objects.count(),
        "active_projects": Project.objects.filter(status=Project.Status.ACTIVE).count(),
        "completed_projects": Project.objects.filter(status=Project.Status.DONE).count(),
        "overdue_tasks": Task.objects.filter(deadline__date__lt=today).exclude(status=Task.Status.DONE).count(),
        "monthly_income": FinanceEntry.objects.filter(
            entry_type=FinanceEntry.EntryType.INCOME,
            date__year=today.year,
            date__month=today.month,
        ).aggregate(total=Sum("amount"))["total"]
        or 0,
        "top_employees": top_employees,
        "kpi": kpi,
        "monthly_income_chart": [{"label": x["month"].strftime("%Y-%m"), "value": float(x["total"] or 0)} for x in monthly_income],
        "annual_income_chart": [{"label": str(x["date__year"]), "value": float(x["total"] or 0)} for x in annual_income],
        "task_status_chart": task_status_chart,
    }
