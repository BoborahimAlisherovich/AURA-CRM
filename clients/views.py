from django.urls import reverse_lazy
from django.views.generic import CreateView, ListView

from accounts.permissions import GroupRequiredMixin
from clients.forms import ClientForm
from clients.models import Client


class ClientListView(GroupRequiredMixin, ListView):
	model = Client
	template_name = "clients/list.html"
	context_object_name = "clients"
	allowed_groups = ["Admin", "Sales Manager", "Marketing Manager"]


class ClientCreateView(GroupRequiredMixin, CreateView):
	model = Client
	form_class = ClientForm
	template_name = "shared/form.html"
	success_url = reverse_lazy("clients:list")
	allowed_groups = ["Admin", "Sales Manager", "Marketing Manager"]

	def get_context_data(self, **kwargs):
		context = super().get_context_data(**kwargs)
		context["title"] = "Yangi mijoz"
		return context
