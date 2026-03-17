import json
from django.http import JsonResponse
from django.urls import reverse_lazy
from django.views.generic import CreateView, ListView
from django.views.decorators.http import require_POST
from django.contrib.auth.decorators import login_required

from accounts.permissions import GroupRequiredMixin
from tasks.forms import TaskForm
from tasks.models import Task


class TaskListView(GroupRequiredMixin, ListView):
	model = Task
	template_name = "tasks/list.html"
	context_object_name = "tasks"
	allowed_groups = ["Admin", "Developer"]


class TaskCreateView(GroupRequiredMixin, CreateView):
	model = Task
	form_class = TaskForm
	template_name = "shared/form.html"
	success_url = reverse_lazy("tasks:list")
	allowed_groups = ["Admin", "Developer"]

	def form_valid(self, form):
		form.instance.created_by = self.request.user
		return super().form_valid(form)

	def get_context_data(self, **kwargs):
		context = super().get_context_data(**kwargs)
		context["title"] = "Yangi task"
		return context

@login_required
@require_POST
def update_task_status(request):
    try:
        data = json.loads(request.body)
        task_id = data.get('task_id')
        new_status = data.get('status')
        task = Task.objects.get(id=task_id)
        task.status = new_status
        task.save()
        return JsonResponse({'success': True})
    except Exception as e:
        return JsonResponse({'success': False, 'error': str(e)}, status=400)
