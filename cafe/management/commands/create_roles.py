from django.core.management.base import BaseCommand
from django.contrib.auth import get_user_model
from django.contrib.auth.models import Group

User = get_user_model()


class Command(BaseCommand):
    help = 'Создаёт группы manager и cook, и тестовых пользователей'

    def handle(self, *args, **kwargs):
        # Создаём группы
        manager_group, _ = Group.objects.get_or_create(name='manager')
        cook_group, _ = Group.objects.get_or_create(name='cook')
        self.stdout.write('Группы manager и cook созданы.')

        # Пользователь-менеджер
        if not User.objects.filter(username='manager1').exists():
            user = User.objects.create_user(
                username='manager1',
                password='manager123',
                first_name='Менеджер',
                last_name='Кафе'
            )
            user.groups.add(manager_group)
            self.stdout.write('Пользователь manager1 создан (пароль: manager123)')
        else:
            self.stdout.write('Пользователь manager1 уже существует.')

        # Пользователь-повар
        if not User.objects.filter(username='cook1').exists():
            user = User.objects.create_user(
                username='cook1',
                password='cook123456',
                first_name='Повар',
                last_name='Кафе'
            )
            user.groups.add(cook_group)
            self.stdout.write('Пользователь cook1 создан (пароль: cook123456)')
        else:
            self.stdout.write('Пользователь cook1 уже существует.')

        self.stdout.write(self.style.SUCCESS('Готово!'))
