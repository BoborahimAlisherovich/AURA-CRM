from django.urls import reverse_lazy
from django.views.generic import CreateView, ListView

from accounts.permissions import GroupRequiredMixin
from leads.forms import LeadForm
from leads.models import Lead


class LeadListView(GroupRequiredMixin, ListView):
	model = Lead
	template_name = "leads/list.html"
	context_object_name = "leads"
	allowed_groups = ["Admin", "Sales Manager", "Marketing Manager"]


class LeadCreateView(GroupRequiredMixin, CreateView):
	model = Lead
	form_class = LeadForm
	template_name = "shared/form.html"
	success_url = reverse_lazy("leads:list")
	allowed_groups = ["Admin", "Sales Manager", "Marketing Manager"]

	def get_context_data(self, **kwargs):
		context = super().get_context_data(**kwargs)
		context["title"] = "Yangi lead"
		return context
