from django.shortcuts import render
from rest_framework import viewsets, status
from rest_framework.views import APIView
from rest_framework.response import Response
from rest_framework.permissions import IsAuthenticated, AllowAny
from rest_framework_simplejwt.tokens import RefreshToken
from rest_framework_simplejwt.views import TokenObtainPairView
from rest_framework.decorators import action
from django.contrib.auth import get_user_model

from .models import Project, Issue, Comment, User, ProjectMember
from .serializers import (
    ProjectSerializer, 
    IssueSerializer, 
    CommentSerializer, 
    UserSerializer, 
    SignupSerializer
)
from .permissions import (
    IsProjectMember,
    IsProjectMaintainer,
    IsReporterOrMaintainer,
    IsCommentAuthor,
)


class SignupView(APIView):
    permission_classes = [AllowAny]

    def post(self, request):
        serializer = SignupSerializer(data=request.data)
        serializer.is_valid(raise_exception=True)
        user = serializer.save()

        refresh = RefreshToken.for_user(user)

        return Response(
            {
                "user": UserSerializer(user).data,
                "access": str(refresh.access_token),
                "refresh": str(refresh),
            },
            status=status.HTTP_201_CREATED,
        )

class LoginView(TokenObtainPairView):
    pass

class MeView(APIView):
    permission_classes = [IsAuthenticated]

    def get(self, request):
        return Response(UserSerializer(request.user).data)

class ProjectViewSet(viewsets.ModelViewSet):
    serializer_class = ProjectSerializer
    permission_classes = [IsAuthenticated, IsProjectMember]

    def get_queryset(self):
        return Project.objects.filter(
            members__user=self.request.user
        ).distinct()

    def get_permissions(self):
        if self.action in ["update", "partial_update", "destroy"]:
            return [IsAuthenticated(), IsProjectMaintainer()]
        return super().get_permissions()

    def perform_create(self, serializer):
        project = serializer.save()
        project.members.create(
            user=self.request.user,
            role="maintainer"
        )

    @action(detail=True, methods=["get", "post"], url_path="issues")
    def issues(self, request, pk=None):
        if request.method == "GET":
            issues = Issue.objects.filter(
                project_id=pk,
                project__members__user=request.user
            )

            status_param = request.query_params.get("status")
            priority = request.query_params.get("priority")
            q = request.query_params.get("q")

            if status_param:
                issues = issues.filter(status=status_param)
            if priority:
                issues = issues.filter(priority=priority)
            if q:
                issues = issues.filter(title__icontains=q)

            serializer = IssueSerializer(issues, many=True)
            return Response(serializer.data)

        serializer = IssueSerializer(data=request.data)
        serializer.is_valid(raise_exception=True)

        assignee = serializer.validated_data.get("assignee")
        if assignee and not Project.objects.filter(
            id=pk,
            members__user=assignee
        ).exists():
            return Response(
                {"assignee_id": ["User is not a member of this project"]},
                status=status.HTTP_400_BAD_REQUEST
            )

        serializer.save(
            project_id=pk,
            reporter=request.user
        )

        return Response(serializer.data, status=status.HTTP_201_CREATED)

    @action(
        detail=True,
        methods=["get", "post"],
        url_path="members",
        permission_classes=[IsAuthenticated, IsProjectMaintainer],
    )
    def members(self, request, pk=None):
        project = self.get_object()

        if request.method == "GET":
            members = project.members.select_related("user")
            data = [
                {
                    "id": m.user.id,
                    "name": getattr(m.user, "name", None) or m.user.email,
                    "email": m.user.email,
                    "role": m.role,
                }
                for m in members
            ]
            return Response(data)

        email = request.data.get("email")
        role = request.data.get("role", "member")

        if not email:
            return Response(
                {"email": ["This field is required."]},
                status=status.HTTP_400_BAD_REQUEST,
            )

        try:
            user = User.objects.get(email=email)
        except User.DoesNotExist:
            return Response(
                {"email": ["User with this email does not exist."]},
                status=status.HTTP_400_BAD_REQUEST,
            )

        ProjectMember.objects.get_or_create(
            project=project,
            user=user,
            defaults={"role": role},
        )

        return Response(status=status.HTTP_201_CREATED)



class IssueViewSet(viewsets.ModelViewSet):
    serializer_class = IssueSerializer
    permission_classes = [IsAuthenticated, IsProjectMember]

    def get_queryset(self):
        queryset = Issue.objects.filter(
            project__members__user=self.request.user
        )

        project_id = self.request.query_params.get("project_id")
        if project_id:
            queryset = queryset.filter(project_id=project_id)

        return queryset

    def get_permissions(self):
        if self.action in ["update", "partial_update", "destroy"]:
            return [IsAuthenticated(), IsReporterOrMaintainer()]
        return super().get_permissions()

    def partial_update(self, request, *args, **kwargs):
        issue = self.get_object()
        serializer = self.get_serializer(
            issue,
            data=request.data,
            partial=True
        )
        serializer.is_valid(raise_exception=True)

        assignee = serializer.validated_data.get("assignee")

        if assignee:
            if not issue.project.members.filter(user=assignee).exists():
                return Response(
                    {"assignee_id": ["User is not a member of this project"]},
                    status=400
                )

        serializer.save()
        return Response(serializer.data)

class CommentViewSet(viewsets.ModelViewSet):
    serializer_class = CommentSerializer
    permission_classes = [IsAuthenticated, IsProjectMember]

    def get_queryset(self):
        return Comment.objects.filter(
            issue_id=self.kwargs["issue_id"]
        )

    def get_permissions(self):
        if self.action == "destroy":
            return [IsAuthenticated(), IsCommentAuthor()]
        return super().get_permissions()

    def perform_create(self, serializer):
        serializer.save(
        author=self.request.user,
        issue_id=self.kwargs["issue_id"]
        )