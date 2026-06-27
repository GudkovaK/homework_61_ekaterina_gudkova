from django.contrib.auth.models import User
from django.db import models

class Project(models.Model):
    name = models.CharField(
        max_length=100,
        verbose_name='Название'
    )
    description = models.TextField(
        null=True,
        blank=True,
        verbose_name='Описание'
    )
    start_date = models.DateField(
        verbose_name='Дата начала'
    )
    end_date = models.DateField(
        null=True,
        blank=True,
        verbose_name='Дата конца'
    )
    users = models.ManyToManyField(
        User,
        blank=True,
        verbose_name='Пользователи',
        related_name='projects'
    )

    class Meta:
        verbose_name = 'Проект'
        verbose_name_plural = 'Проекты'

    def __str__(self):
        return self.name

class Status(models.Model):
    name = models.CharField(max_length=100, verbose_name='Название')
    def __str__(self):
        return self.name

class Type(models.Model):
    name = models.CharField(max_length=100, verbose_name='Название')

    def __str__(self):
        return self.name

class Issue(models.Model):
    summary = models.CharField(
        max_length=200,
        verbose_name='Краткое описание'
    )
    description = models.TextField(
        null=True,
        blank=True,
        verbose_name='Описание'
    )
    status = models.ForeignKey(
        Status,
        on_delete=models.PROTECT,
        verbose_name='Статус'
    )
    type = models.ManyToManyField(
        Type,
        verbose_name='Тип'
    )
    project = models.ForeignKey(
        Project,
        on_delete=models.CASCADE,
        verbose_name='Проект',
        null=True,
        blank=True
    )
    created_at = models.DateTimeField(
        auto_now_add=True,
        verbose_name='Дата и время добавления'
    )
    updated_at = models.DateTimeField(
        auto_now=True,
        verbose_name='Время обновления'
    )

    class Meta:
        verbose_name = 'Задача'
        verbose_name_plural = 'Задачи'

    def __str__(self):
        return self.summary
# Create your models here.
