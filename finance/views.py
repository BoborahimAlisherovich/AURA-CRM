from django.urls import reverse_lazy
from django.views.generic import CreateView, ListView

from accounts.permissions import GroupRequiredMixin
from finance.forms import FinanceEntryForm
from finance.models import FinanceEntry
from finance.services import get_finance_summary


class FinanceListView(GroupRequiredMixin, ListView):
	model = FinanceEntry
	template_name = "finance/list.html"
	context_object_name = "entries"
	allowed_groups = ["Admin", "Finance Manager"]

	def get_context_data(self, **kwargs):
		context = super().get_context_data(**kwargs)
		summary = get_finance_summary()
		context.update(summary)
		return context


class FinanceCreateView(GroupRequiredMixin, CreateView):
	model = FinanceEntry
	form_class = FinanceEntryForm
	template_name = "shared/form.html"
	success_url = reverse_lazy("finance:list")
	allowed_groups = ["Admin", "Finance Manager"]

	def form_valid(self, form):
		form.instance.created_by = self.request.user
		return super().form_valid(form)

	def get_context_data(self, **kwargs):
		context = super().get_context_data(**kwargs)
		context["title"] = "Yangi moliyaviy yozuv"
		return context
