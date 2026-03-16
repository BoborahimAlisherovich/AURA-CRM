from django.urls import reverse_lazy
from django.views.generic import CreateView, ListView

from accounts.permissions import GroupRequiredMixin
from startups.forms import StartupIdeaForm
from startups.models import StartupIdea


class StartupIdeaListView(GroupRequiredMixin, ListView):
	model = StartupIdea
	template_name = "startups/list.html"
	context_object_name = "ideas"
	allowed_groups = ["Admin", "Marketing Manager"]


class StartupIdeaCreateView(GroupRequiredMixin, CreateView):
	model = StartupIdea
	form_class = StartupIdeaForm
	template_name = "shared/form.html"
	success_url = reverse_lazy("startups:list")
	allowed_groups = ["Admin", "Marketing Manager"]

	def get_context_data(self, **kwargs):
		context = super().get_context_data(**kwargs)
		context["title"] = "Yangi startup g'oya"
		return context
