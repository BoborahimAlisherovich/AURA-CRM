from django.urls import path

from leads.views import LeadCreateView, LeadListView

app_name = "leads"

urlpatterns = [
    path("", LeadListView.as_view(), name="list"),
    path("create/", LeadCreateView.as_view(), name="create"),
]
