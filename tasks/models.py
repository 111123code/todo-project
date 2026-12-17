from django.db import models
from django.conf import settings



class Task(models.Model):
    STATUS_CHOICES = [

        ('new', 'Новая'),
        ('in_progress', 'В работе'),
        ('done', 'Готово'),
    ]
    PRIORITY_CHOICES = [
        ('low', 'Низкий'),
        ('medium', 'Средний'),
        ('high', 'Высокий'),
    ]
    user = models.ForeignKey(settings.AUTH_USER_MODEL, on_delete=models.CASCADE,
                             verbose_name='Владелец', null=True, blank=True)

    title = models.CharField('Название', max_length=200)
    description = models.TextField('Описание', blank=True)
    status = models.CharField('Статус', max_length=20,
                              choices=STATUS_CHOICES, default='new')
    priority = models.CharField('Приоритет', max_length=20,
                                choices=PRIORITY_CHOICES, default='medium')
    created_at = models.DateTimeField('Создано', auto_now_add=True)
    due_date = models.DateField('Срок', null=True, blank=True)
    is_done = models.BooleanField(default=False)
    is_archived = models.BooleanField('В архиве', default=False)

    class Meta:
        ordering = ['-created_at']
        verbose_name = 'Задача'
        verbose_name_plural = 'Задачи'

    def __str__(self):
        return self.title
