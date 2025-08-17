from django.core.management.base import BaseCommand
from django.contrib.auth import get_user_model

class Command(BaseCommand):
    help = 'Seed a user with predefined email and password.'

    def handle(self, *args, **options):
        User = get_user_model()
        email = 'cassiocoutinho258@gmail.com'
        password = 'Lc181340sl@?'
        if not User.objects.filter(email=email).exists():
            User.objects.create_user(username=email, email=email, password=password)
            self.stdout.write(self.style.SUCCESS(f'User {email} created successfully.'))
        else:
            self.stdout.write(self.style.WARNING(f'User {email} already exists.'))
                                                                                                                                      