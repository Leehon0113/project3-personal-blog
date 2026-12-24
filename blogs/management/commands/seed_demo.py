"""One-command demo setup: superuser, two accounts (Mina/Kai) and two short posts.

Run after migrate: python manage.py seed_demo
"""
from django.contrib.auth import get_user_model
from django.core.management.base import BaseCommand

from blogs.models import BlogPost


class Command(BaseCommand):
    help = "Create demo accounts and two initial blog posts (idempotent)."

    def handle(self, *args, **options):
        User = get_user_model()

        # 1) Django superuser (can also add posts via /admin/)
        admin, created = User.objects.get_or_create(
            username="admin",
            defaults={"email": "admin@example.com", "is_staff": True, "is_superuser": True},
        )
        if created:
            admin.set_password("admin123456")
            admin.save()
            self.stdout.write("Created superuser: admin / admin123456")

        # 2) Two ordinary accounts used to demonstrate the ownership rule
        mina, created = User.objects.get_or_create(username="Mina")
        if created:
            mina.set_password("mina123456")
            mina.save()
            self.stdout.write("Created account: Mina / mina123456")

        kai, created = User.objects.get_or_create(username="Kai")
        if created:
            kai.set_password("kai123456")
            kai.save()
            self.stdout.write("Created account: Kai / kai123456")

        # 3) Two short posts visible on the public homepage
        initial_posts = [
            (
                "Hello from My Personal Blog",
                "Welcome! This is my first post. I built this site with Django to "
                "practise models, forms, templates, and authentication. Every visitor "
                "can read these notes without signing in.",
                mina,
            ),
            (
                "Why I Am Learning Django",
                "Django gives me a clean way to connect a database to a web page: "
                "a BlogPost model, two forms for writing and editing, and view-level "
                "checks that keep each author in charge of their own articles.",
                mina,
            ),
        ]
        for title, text, owner in initial_posts:
            if not BlogPost.objects.filter(title=title, owner=owner).exists():
                BlogPost.objects.create(title=title, text=text, owner=owner)
                self.stdout.write(f"Created post: {title}")

        self.stdout.write(self.style.SUCCESS("Demo data ready. Run: python manage.py runserver"))
