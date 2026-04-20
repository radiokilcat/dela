from django.db import models
from django.contrib.auth.models import User


class Project(models.Model):
    COLOR_CHOICES = [
        ('#6366f1', 'Индиго'),
        ('#10b981', 'Зелёный'),
        ('#f59e0b', 'Янтарный'),
        ('#ef4444', 'Красный'),
        ('#3b82f6', 'Синий'),
        ('#8b5cf6', 'Фиолетовый'),
        ('#ec4899', 'Розовый'),
        ('#14b8a6', 'Бирюзовый'),
    ]

    name = models.CharField('Название', max_length=200)
    description = models.TextField('Описание', blank=True)
    owner = models.ForeignKey(
        User,
        on_delete=models.CASCADE,
        related_name='projects',
        verbose_name='Владелец',
    )
    color = models.CharField(
        'Цвет-метка',
        max_length=7,
        choices=COLOR_CHOICES,
        default='#6366f1',
    )
    created_at = models.DateTimeField('Создан', auto_now_add=True)
    updated_at = models.DateTimeField('Обновлён', auto_now=True)

    class Meta:
        verbose_name = 'Проект'
        verbose_name_plural = 'Проекты'
        ordering = ['-created_at']

    def __str__(self):
        return self.name

    def task_count(self):
        return self.tasks.count()

    def open_task_count(self):
        return self.tasks.exclude(status='done').count()
