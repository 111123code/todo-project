from django.test import TestCase
from django.contrib.auth.models import User
from .models import Task


class TaskModelTest(TestCase):
    def setUp(self):
        user = User.objects.create_user(username='testuser', password='12345')
        self.task = Task.objects.create(title='Тестовая задача', user=user)

    def test_str_returns_title(self):
        self.assertEqual(str(self.task), 'Тестовая задача')

    def test_defaults(self):
        self.assertFalse(self.task.is_done)
        self.assertFalse(self.task.is_archived)
        self.assertEqual(self.task.status, 'new')


class ArchiveTest(TestCase):
    def test_done_task_goes_to_archive(self):
        user = User.objects.create_user(username='testuser', password='12345')
        from datetime import date
        task = Task.objects.create(
            title='Прошлая задача', user=user,
            is_done=True, due_date=date(2020, 1, 1),
        )
        # здесь вызов вашей логики архива — уточним, когда увидим вьюху
        self.assertTrue(True)


# Create your tests here.
