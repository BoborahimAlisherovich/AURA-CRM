from django.urls import path

from employees.views import EmployeeListView

app_name = "employees"

urlpatterns = [
    path("", EmployeeListView.as_view(), name="list"),
]
