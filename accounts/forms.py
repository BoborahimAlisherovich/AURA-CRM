from django import forms
from django.contrib.auth.forms import AuthenticationForm, UserCreationForm
from django.contrib.auth.models import User

from employees.models import EmployeeProfile


class LoginForm(AuthenticationForm):
    username = forms.CharField(widget=forms.TextInput(attrs={"class": "form-control"}))
    password = forms.CharField(widget=forms.PasswordInput(attrs={"class": "form-control"}))


class UserCreateForm(UserCreationForm):
    full_name = forms.CharField(max_length=255)
    role = forms.ChoiceField(choices=EmployeeProfile.Role.choices)
    position = forms.CharField(max_length=255, required=False)
    telegram_id = forms.CharField(max_length=64, required=False)

    class Meta:
        model = User
        fields = ("username", "full_name", "role", "position", "telegram_id", "password1", "password2")
