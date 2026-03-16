from django.core.management.base import BaseCommand

from accounts.services import ensure_roles


class Command(BaseCommand):
    help = "Create default CRM roles as Django Groups"

    def handle(self, *args, **options):
        ensure_roles()
        self.stdout.write(self.style.SUCCESS("Roles created/ensured successfully."))
