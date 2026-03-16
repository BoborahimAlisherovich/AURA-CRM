from django.contrib.auth.decorators import login_required
from django.shortcuts import render

from dashboard.services import get_dashboard_metrics


@login_required
def dashboard_home(request):
	metrics = get_dashboard_metrics()
	return render(request, "dashboard/home.html", metrics)
