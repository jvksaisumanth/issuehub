from django.urls import path, include
from rest_framework.routers import DefaultRouter
from rest_framework_simplejwt.views import TokenRefreshView
from .views import (
    ProjectViewSet, 
    IssueViewSet, 
    CommentViewSet, 
    SignupView, 
    LoginView,
    MeView,
)

router = DefaultRouter()
router.register("projects", ProjectViewSet, basename="project")
router.register("issues", IssueViewSet, basename="issue")

urlpatterns = [
    path("", include(router.urls)),
    path("auth/signup/", SignupView.as_view()),
    path("auth/login/", LoginView.as_view()),
    path("auth/token/refresh/", TokenRefreshView.as_view()),
    path("me/", MeView.as_view()),
    path(
        "issues/<int:issue_id>/comments/",
        CommentViewSet.as_view({
            "get": "list",
            "post": "create",
        }),
        name="issue-comments",
    ),
]
