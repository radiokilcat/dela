from django.db import models
from django.contrib.auth.models import User
from django.utils import timezone
from projects.models import Project


class Task(models.Model):
    STATUS_CHOICES = [
        ('todo', 'К выполнению'),
        ('in_progress', 'В процессе'),
        ('review', 'На проверке'),
        ('done', 'Готово'),
    ]

    PRIORITY_CHOICES = [
        ('low', 'Низкий'),
        ('medium', 'Средний'),
        ('high', 'Высокий'),
        ('critical', 'Критический'),
    ]

    title = models.CharField('Название', max_length=300)
    description = models.TextField('Описание', blank=True)
    project = models.ForeignKey(
        Project,
        on_delete=models.CASCADE,
        related_name='tasks',
        verbose_name='Проект',
    )
    status = models.CharField(
        'Статус',
        max_length=20,
        choices=STATUS_CHOICES,
        default='todo',
    )
    priority = models.CharField(
        'Приоритет',
        max_length=20,
        choices=PRIORITY_CHOICES,
        default='medium',
    )
    due_date = models.DateField('Срок выполнения', null=True, blank=True)
    creator = models.ForeignKey(
        User,
        on_delete=models.CASCADE,
        related_name='created_tasks',
        verbose_name='Создатель',
    )
    assignee = models.ForeignKey(
        User,
        on_delete=models.SET_NULL,
        null=True,
        blank=True,
        related_name='assigned_tasks',
        verbose_name='Исполнитель',
    )
    created_at = models.DateTimeField('Создана', auto_now_add=True)
    updated_at = models.DateTimeField('Обновлена', auto_now=True)

    class Meta:
        verbose_name = 'Задача'
        verbose_name_plural = 'Задачи'
        ordering = ['-priority', 'due_date']

    def __str__(self):
        return self.title

    def is_overdue(self):
        """Задача просрочена: срок прошёл и статус не «Готово»."""
        if self.due_date and self.status != 'done':
            return self.due_date < timezone.localdate()
        return False

    def is_due_today(self):
        return self.due_date == timezone.localdate()

    # Словари для шаблонов (Bootstrap-классы и иконки)
    STATUS_BADGE = {
        'todo': 'secondary',
        'in_progress': 'primary',
        'review': 'warning',
        'done': 'success',
    }

    PRIORITY_BADGE = {
        'low': 'info',
        'medium': 'secondary',
        'high': 'warning',
        'critical': 'danger',
    }

    def status_badge(self):
        return self.STATUS_BADGE.get(self.status, 'secondary')

    def priority_badge(self):
        return self.PRIORITY_BADGE.get(self.priority, 'secondary')
