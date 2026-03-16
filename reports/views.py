from django.contrib.auth.decorators import login_required, user_passes_test
from django.shortcuts import render


def _can_view_reports(user):
	return user.is_superuser or user.groups.filter(name__in=["Admin", "Finance Manager"]).exists()


@login_required
@user_passes_test(_can_view_reports)
def report_index(request):
	return render(request, "reports/index.html")
