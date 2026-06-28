from django.core.management.base import BaseCommand
from django.contrib.auth.models import User, Group, Permission


class Command(BaseCommand):
    def handle(self, *args, **options):
        manager_group, _ = Group.objects.get_or_create(name='Project Manager')
        lead_group, _ = Group.objects.get_or_create(name='Team Lead')
        dev_group, _ = Group.objects.get_or_create(name='Developer')

        manager = User.objects.create_user(username='manager', password='manager')
        manager.groups.add(manager_group)

        lead = User.objects.create_user(username='lead', password='lead')
        lead.groups.add(lead_group)

        dev = User.objects.create_user(username='dev', password='dev')
        dev.groups.add(dev_group)

        self.stdout.write('Группы и пользователи созданы!')