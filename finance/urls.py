from django.urls import path

from finance.views import FinanceCreateView, FinanceListView

app_name = "finance"

urlpatterns = [
    path("", FinanceListView.as_view(), name="list"),
    path("create/", FinanceCreateView.as_view(), name="create"),
]
