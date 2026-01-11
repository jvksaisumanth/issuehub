import random
from django.core.management.base import BaseCommand
from django.contrib.auth import get_user_model
from django.utils.text import slugify

from core.models import Project, ProjectMember, Issue, Comment

User = get_user_model()


class Command(BaseCommand):
    help = "Seed demo data for IssueHub"

    def handle(self, *args, **options):
        self.stdout.write("Seeding demo data...")


        users = []
        for i in range(1, 6):
            user, _ = User.objects.get_or_create(
                email=f"user{i}@demo.com",
                defaults={
                    "name": f"User {i}",
                    "password": "password123",
                },
            )
            
            user.set_password("password123")
            user.save()
            users.append(user)

        self.stdout.write("Users created")


        projects = []
        for i in range(1, 3):
            project, _ = Project.objects.get_or_create(
                key=f"DEMO{i}",
                defaults={
                    "name": f"Demo Project {i}",
                    "description": "Demo project for IssueHub",
                },
            )
            projects.append(project)


            for user in users:
                ProjectMember.objects.get_or_create(
                    project=project,
                    user=user,
                    defaults={
                        "role": "maintainer" if user == users[0] else "member"
                    },
                )

        self.stdout.write("Projects created")


        titles = [
            "Login page broken",
            "API returns 500",
            "UI alignment issue",
            "Performance degradation",
            "Missing validation",
            "Crash on submit",
            "Permissions incorrect",
            "Search not working",
            "Data inconsistency",
            "Deployment failure",
        ]

        for project in projects:
            for i in range(10):
                issue = Issue.objects.create(
                    project=project,
                    title=random.choice(titles),
                    description="This is a demo issue.",
                    status=random.choice(["open", "in_progress", "resolved"]),
                    priority=random.choice(["low", "medium", "high"]),
                    reporter=random.choice(users),
                    assignee=random.choice(users),
                )


                for _ in range(random.randint(1, 3)):
                    Comment.objects.create(
                        issue=issue,
                        author=random.choice(users),
                        body="This is a demo comment.",
                    )

        self.stdout.write("✔ Issues & comments created")

        self.stdout.write(self.style.SUCCESS("🎉 Demo data seeded successfully!"))
