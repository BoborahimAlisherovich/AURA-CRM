from django.urls import reverse_lazy
from django.views.generic import CreateView, ListView

from accounts.permissions import GroupRequiredMixin
from projects.forms import ProjectForm
from projects.models import Project


class ProjectListView(GroupRequiredMixin, ListView):
	model = Project
	template_name = "projects/list.html"
	context_object_name = "projects"
	allowed_groups = ["Admin", "Developer"]


class ProjectCreateView(GroupRequiredMixin, CreateView):
	model = Project
	form_class = ProjectForm
	template_name = "shared/form.html"
	success_url = reverse_lazy("projects:list")
	allowed_groups = ["Admin", "Developer"]

	def get_context_data(self, **kwargs):
		context = super().get_context_data(**kwargs)
		context["title"] = "Yangi loyiha"
		return context
