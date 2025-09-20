from django.db.models.signals import post_save
from django.dispatch import receiver
from django.contrib.auth.models import User
from django.db import connection, ProgrammingError, OperationalError

from .models import Profile

def _profile_table_exists() -> bool:
    try:
        with connection.cursor() as cur:
            cur.execute("SELECT to_regclass('public.accounts_profile');")
            row = cur.fetchone()
            return bool(row and row[0])
    except Exception:
        return False

@receiver(post_save, sender=User)
def create_profile(sender, instance, created, **kwargs):
    if not created:
        return

    if not _profile_table_exists():
        return
    try:
        Profile.objects.get_or_create(
            user=instance,
            defaults={
                "full_name": instance.get_full_name() or instance.username,
                "nickname": instance.username,
            }
        )
    except (ProgrammingError, OperationalError):
        pass
