from django.urls import path

from startups.views import StartupIdeaCreateView, StartupIdeaListView

app_name = "startups"

urlpatterns = [
    path("", StartupIdeaListView.as_view(), name="list"),
    path("create/", StartupIdeaCreateView.as_view(), name="create"),
]
