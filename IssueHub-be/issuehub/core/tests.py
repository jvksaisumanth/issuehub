from rest_framework.test import APITestCase, APIClient
from django.contrib.auth import get_user_model
from core.models import Project, ProjectMember, Issue, Comment

User = get_user_model()


class IssueHubAPITests(APITestCase):
    def setUp(self):
        # users
        self.user = User.objects.create_user(
            email="user@test.com",
            name="User",
            password="password123",
        )
        self.other_user = User.objects.create_user(
            email="other@test.com",
            name="Other",
            password="password123",
        )

        self.client = APIClient()
        self.client.force_authenticate(user=self.user)

        # project
        self.project = Project.objects.create(
            name="Test Project",
            key="TP",
            description="Test",
        )
        ProjectMember.objects.create(
            project=self.project,
            user=self.user,
            role="maintainer",
        )


    def test_signup(self):
        res = self.client.post("/api/auth/signup/", {
            "email": "new@test.com",
            "name": "New",
            "password": "password123",
        })
        self.assertEqual(res.status_code, 201)
        self.assertIn("access", res.data)

    def test_login(self):
        res = self.client.post("/api/auth/login/", {
            "email": "user@test.com",
            "password": "password123",
        })
        self.assertEqual(res.status_code, 200)
        self.assertIn("access", res.data)

    def test_me_requires_auth(self):
        unauth = APIClient()
        res = unauth.get("/api/me/")
        self.assertEqual(res.status_code, 401)


    def test_create_project(self):
        res = self.client.post("/api/projects/", {
            "name": "New Project",
            "key": "NP",
            "description": "Desc",
        })
        self.assertEqual(res.status_code, 201)
        self.assertTrue(
            ProjectMember.objects.filter(
                project_id=res.data["id"],
                user=self.user,
                role="maintainer",
            ).exists()
        )

    def test_list_projects_only_member(self):
        res = self.client.get("/api/projects/")
        self.assertEqual(res.status_code, 200)
        self.assertEqual(len(res.data), 1)


    def test_create_issue(self):
        res = self.client.post(
            f"/api/projects/{self.project.id}/issues/",
            {
                "title": "Bug",
                "description": "Broken",
                "priority": "high",
            },
        )
        self.assertEqual(res.status_code, 201)
        self.assertEqual(res.data["title"], "Bug")

    def test_assign_non_member_fails(self):
        res = self.client.post(
            f"/api/projects/{self.project.id}/issues/",
            {
                "title": "Bug",
                "description": "Broken",
                "assignee_id": self.other_user.id,
            },
        )
        self.assertEqual(res.status_code, 400)

    def test_list_project_issues(self):
        Issue.objects.create(
            project=self.project,
            title="Bug",
            description="Broken",
            reporter=self.user,
        )
        res = self.client.get(f"/api/projects/{self.project.id}/issues/")
        self.assertEqual(res.status_code, 200)
        self.assertEqual(len(res.data), 1)


    def test_update_issue_status(self):
        issue = Issue.objects.create(
            project=self.project,
            title="Bug",
            description="Broken",
            reporter=self.user,
        )
        res = self.client.patch(
            f"/api/issues/{issue.id}/",
            {"status": "resolved"},
        )
        self.assertEqual(res.status_code, 200)
        self.assertEqual(res.data["status"], "resolved")


    def test_add_comment(self):
        issue = Issue.objects.create(
            project=self.project,
            title="Bug",
            description="Broken",
            reporter=self.user,
        )
        res = self.client.post(
            f"/api/issues/{issue.id}/comments/",
            {"body": "Test comment"},
        )
        self.assertEqual(res.status_code, 201)
        self.assertEqual(res.data["body"], "Test comment")


    def test_add_project_member(self):
        res = self.client.post(
            f"/api/projects/{self.project.id}/members/",
            {
                "email": self.other_user.email,
                "role": "member",
            },
        )
        self.assertEqual(res.status_code, 201)
        self.assertTrue(
            ProjectMember.objects.filter(
                project=self.project,
                user=self.other_user,
            ).exists()
        )

    def test_non_maintainer_cannot_add_member(self):
        ProjectMember.objects.create(
            project=self.project,
            user=self.other_user,
            role="member",
        )

        client = APIClient()
        client.force_authenticate(user=self.other_user)

        res = client.post(
            f"/api/projects/{self.project.id}/members/",
            {
                "email": "x@test.com",
            },
        )
        self.assertEqual(res.status_code, 403)
