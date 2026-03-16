from django.contrib.auth.models import Group

from employees.models import EmployeeProfile


ROLE_GROUP_MAP = {
    EmployeeProfile.Role.ADMIN: "Admin",
    EmployeeProfile.Role.SALES: "Sales Manager",
    EmployeeProfile.Role.MARKETING: "Marketing Manager",
    EmployeeProfile.Role.DEVELOPER: "Developer",
    EmployeeProfile.Role.FINANCE: "Finance Manager",
}


def ensure_roles():
    for group_name in ROLE_GROUP_MAP.values():
        Group.objects.get_or_create(name=group_name)


def assign_role_to_user(user, role):
    ensure_roles()
    group_name = ROLE_GROUP_MAP[role]
    group = Group.objects.get(name=group_name)
    user.groups.clear()
    user.groups.add(group)
