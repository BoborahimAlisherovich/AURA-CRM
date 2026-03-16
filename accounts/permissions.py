from django.contrib.auth.mixins import LoginRequiredMixin, UserPassesTestMixin


class GroupRequiredMixin(LoginRequiredMixin, UserPassesTestMixin):
    allowed_groups = []

    def test_func(self):
        if self.request.user.is_superuser:
            return True
        return self.request.user.groups.filter(name__in=self.allowed_groups).exists()
