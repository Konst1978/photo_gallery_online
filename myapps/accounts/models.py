from django.db import models
from django.contrib.auth.models import User

class Profile(models.Model):
    user = models.OneToOneField(User, on_delete=models.CASCADE, related_name="profile")
    full_name = models.CharField("Полное имя", max_length=200)
    city = models.CharField("Город", max_length=120, blank=True)
    country = models.CharField("Страна", max_length=120, blank=True)
    nickname = models.CharField("Никнейм", max_length=120, unique=True)

    def __str__(self):
        return self.nickname or self.user.username
