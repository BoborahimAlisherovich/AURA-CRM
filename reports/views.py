from django.contrib.auth.decorators import login_required, user_passes_test
from django.shortcuts import render
from django.db.models import Sum
from finance.models import FinanceEntry
from django.utils import timezone
from datetime import timedelta

def _can_view_reports(user):
    return user.is_superuser or user.groups.filter(name__in=["Admin", "Finance Manager"]).exists()


@login_required
@user_passes_test(_can_view_reports)
def report_index(request):
    today = timezone.localdate()
    first_day_of_month = today.replace(day=1)
    
    # Calculate totals
    total_income = FinanceEntry.objects.filter(entry_type=FinanceEntry.EntryType.INCOME).aggregate(total=Sum('amount'))['total'] or 0
    total_expense = FinanceEntry.objects.filter(entry_type=FinanceEntry.EntryType.EXPENSE).aggregate(total=Sum('amount'))['total'] or 0
    net_profit = total_income - total_expense
    
    # Calculate monthly totals
    monthly_income = FinanceEntry.objects.filter(
        entry_type=FinanceEntry.EntryType.INCOME, 
        date__gte=first_day_of_month
    ).aggregate(total=Sum('amount'))['total'] or 0
    
    monthly_expense = FinanceEntry.objects.filter(
        entry_type=FinanceEntry.EntryType.EXPENSE, 
        date__gte=first_day_of_month
    ).aggregate(total=Sum('amount'))['total'] or 0
    
    monthly_profit = monthly_income - monthly_expense
    
    # Get recent transactions
    recent_transactions = FinanceEntry.objects.all().order_by('-date', '-created_at')[:10]
    
    context = {
        'total_income': total_income,
        'total_expense': total_expense,
        'net_profit': net_profit,
        'monthly_income': monthly_income,
        'monthly_expense': monthly_expense,
        'monthly_profit': monthly_profit,
        'recent_transactions': recent_transactions,
        'current_month': today.strftime('%B %Y')
    }
    return render(request, "reports/index.html", context)
