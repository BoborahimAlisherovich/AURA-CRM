from django.urls import path

from reports.views import report_index

app_name = "reports"

urlpatterns = [
    path("", report_index, name="index"),
]
