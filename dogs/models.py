from django.db import models


class Breed(models.Model):  # Модель для создания породы
    name = models.CharField(
        max_length=100,
        verbose_name="Название породы",
        help_text="Введите название породы",
    )
    description = models.TextField(
        blank=True,
        null=True,
        verbose_name="Описание породы",
        help_text="Укажите описание породы",
    )

    class Meta:
        verbose_name = "Порода"
        verbose_name_plural = "Породы"


class Dog(models.Model):  # Модель для создания собаки
    name = models.CharField(
        max_length=100, verbose_name="Имя собаки", help_text="Укажите имя собаки"
    )
    breed = models.ForeignKey(
        Breed,
        on_delete=models.SET_NULL,
        verbose_name="Порода",
        help_text="Укажите породу",
        blank=True,
        null=True,
    )
    photo = models.ImageField(
        upload_to="dogs/photo",
        blank=True,
        null=True,
        verbose_name="Изображение собаки",
        help_text="Загрузите изображение собаки",
    )
    date_born = models.DateField(
        verbose_name="Дата рождения собаки",
        help_text="Укажите дату рождения собаки",
        blank=True,
        null=True,
    )

    class Meta:
        verbose_name = "Собака"
        verbose_name_plural = "Собаки"
