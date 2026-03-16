from django.db.models.signals import m2m_changed, post_save
from django.dispatch import receiver

from employees.models import EmployeeProfile
from tasks.models import Task
from tasks.services import send_telegram_message


@receiver(m2m_changed, sender=Task.assigned_to.through)
def notify_on_task_assignment(sender, instance, action, **kwargs):
    if action != "post_add":
        return
    users = instance.assigned_to.all()
    for user in users:
        profile = EmployeeProfile.objects.filter(user=user).first()
        if profile and profile.telegram_id:
            send_telegram_message(profile.telegram_id, f"Yangi task: {instance.title}")


@receiver(post_save, sender=Task)
def notify_admin_on_task_done(sender, instance, created, **kwargs):
    if created or instance.status != Task.Status.DONE:
        return
    admins = EmployeeProfile.objects.filter(role=EmployeeProfile.Role.ADMIN).exclude(telegram_id="")
    for admin in admins:
        send_telegram_message(admin.telegram_id, f"Task tugallandi: {instance.title}")
