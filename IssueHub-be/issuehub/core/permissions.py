from rest_framework.permissions import BasePermission, SAFE_METHODS
from .models import ProjectMember, Issue, Comment, Project


class IsProjectMember(BasePermission):
    def has_object_permission(self, request, view, obj):
        if isinstance(obj, Project):
            project = obj
        elif isinstance(obj, Issue):
            project = obj.project
        elif isinstance(obj, Comment):
            project = obj.issue.project
        else:
            return False

        return ProjectMember.objects.filter(
            project=project,
            user=request.user,
        ).exists()


class IsProjectMaintainer(BasePermission):
    def has_object_permission(self, request, view, obj):
        if isinstance(obj, Project):
            project = obj
        elif isinstance(obj, Issue):
            project = obj.project
        elif isinstance(obj, Comment):
            project = obj.issue.project
        else:
            return False

        return ProjectMember.objects.filter(
            project=project,
            user=request.user,
            role="maintainer",
        ).exists()


class IsReporterOrMaintainer(BasePermission):
    def has_object_permission(self, request, view, obj):
        if request.method in SAFE_METHODS:
            return True

        return (
            obj.reporter == request.user
            or ProjectMember.objects.filter(
                project=obj.project,
                user=request.user,
                role="maintainer",
            ).exists()
        )


class IsCommentAuthor(BasePermission):
    def has_object_permission(self, request, view, obj):
        return obj.author == request.user
