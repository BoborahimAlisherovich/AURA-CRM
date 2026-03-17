from django.urls import path
from tasks.views import TaskCreateView, TaskListView, update_task_status

app_name = "tasks"

urlpatterns = [
    path("", TaskListView.as_view(), name="list"),
    path("create/", TaskCreateView.as_view(), name="create"),
    path("api/update-status/", update_task_status, name="update_status"),
]
