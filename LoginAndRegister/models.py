from django.contrib.auth.models import User
from django.db import models

class InvitationCode(models.Model):
    code = models.CharField(
        max_length=6,
        unique=True,
        verbose_name="Инвайт-код",
        primary_key=True,
    )
    used_by = models.OneToOneField(
        User,
        on_delete=models.SET_NULL,
        null=True,
        blank=True,
        related_name='invitation',
        verbose_name="Активировал пользователь"
    )
    is_used = models.BooleanField(default=False)
    models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return self.code

