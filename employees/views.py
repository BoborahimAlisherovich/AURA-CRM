from django.views.generic import ListView

from accounts.permissions import GroupRequiredMixin
from employees.models import EmployeeProfile


class EmployeeListView(GroupRequiredMixin, ListView):
	model = EmployeeProfile
	template_name = "employees/list.html"
	context_object_name = "employees"
	allowed_groups = ["Admin"]
