from datetime import date

from django.db.models import Sum
from django.db.models.functions import TruncMonth

from finance.models import FinanceEntry


def get_finance_summary():
    today = date.today()
    income_total = FinanceEntry.objects.filter(entry_type=FinanceEntry.EntryType.INCOME).aggregate(total=Sum("amount"))["total"] or 0
    expense_total = FinanceEntry.objects.filter(entry_type=FinanceEntry.EntryType.EXPENSE).aggregate(total=Sum("amount"))["total"] or 0

    monthly_income = (
        FinanceEntry.objects.filter(entry_type=FinanceEntry.EntryType.INCOME, date__year=today.year)
        .annotate(month=TruncMonth("date"))
        .values("month")
        .annotate(total=Sum("amount"))
        .order_by("month")
    )

    by_service = (
        FinanceEntry.objects.filter(entry_type=FinanceEntry.EntryType.INCOME)
        .values("service_category")
        .annotate(total=Sum("amount"))
        .order_by("-total")
    )

    return {
        "income_total": income_total,
        "expense_total": expense_total,
        "net_profit": income_total - expense_total,
        "this_month_income": FinanceEntry.objects.filter(
            entry_type=FinanceEntry.EntryType.INCOME,
            date__year=today.year,
            date__month=today.month,
        ).aggregate(total=Sum("amount"))["total"]
        or 0,
        "monthly_chart": [{"label": x["month"].strftime("%Y-%m"), "value": float(x["total"] or 0)} for x in monthly_income],
        "service_income": list(by_service),
    }
