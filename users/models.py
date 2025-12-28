from django.contrib.auth.models import AbstractUser
from django.db import models


class User(AbstractUser):  # Модель пользователя
    username = None
    email = models.EmailField(
        unique=True, verbose_name="Почта", help_text="Укажите почту"
    )
    phone = models.CharField(
        max_length=33,
        blank=True,
        null=True,
        verbose_name="Номер телефона",
        help_text="Укажите номер телефона",
    )
    telegram = models.CharField(
        max_length=50,
        blank=True,
        null=True,
        verbose_name="Ник в телеграм",
        help_text="Укажите ник в телеграм",
    )
    avatar = models.ImageField(
        upload_to="users/avatars",
        blank=True,
        null=True,
        verbose_name="Аватар",
        help_text="Загрузите аватар",
    )

    USERNAME_FIELD = "email"
    REQUIRED_FIELDS = []

    class Meta:
        verbose_name = "Пользователь"
        verbose_name_plural = "Пользователи"
