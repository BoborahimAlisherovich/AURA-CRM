from django.contrib import messages
from django.contrib.auth.views import LoginView, LogoutView
from django.urls import reverse_lazy
from django.views.generic import CreateView

from accounts.forms import LoginForm, UserCreateForm
from accounts.permissions import GroupRequiredMixin
from accounts.services import assign_role_to_user
from employees.models import EmployeeProfile


class UserLoginView(LoginView):
	template_name = "accounts/login.html"
	authentication_form = LoginForm


class UserLogoutView(LogoutView):
	next_page = reverse_lazy("accounts:login")


class UserCreateView(GroupRequiredMixin, CreateView):
	template_name = "accounts/user_create.html"
	form_class = UserCreateForm
	success_url = reverse_lazy("accounts:create_user")
	allowed_groups = ["Admin"]

	def form_valid(self, form):
		user = form.save()
		role = form.cleaned_data["role"]
		assign_role_to_user(user, role)
		EmployeeProfile.objects.create(
			user=user,
			full_name=form.cleaned_data["full_name"],
			position=form.cleaned_data.get("position", ""),
			telegram_id=form.cleaned_data.get("telegram_id", ""),
			role=role,
		)
		messages.success(self.request, "Yangi foydalanuvchi yaratildi.")
		return super().form_valid(form)
