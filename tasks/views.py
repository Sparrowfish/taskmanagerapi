from rest_framework import generics, permissions
from .models import Task
from .serializers import TaskSerializer
from .permissions import IsTaskAssigneeOrOwner
from django.db.models import Q
from django.shortcuts import get_object_or_404
from projects.models import Project

class TaskListCreateView(generics.ListCreateAPIView):
    serializer_class = TaskSerializer
    permission_classes = [permissions.IsAuthenticated]

    def get_queryset(self):
        project_id = self.kwargs['project_id']
        return Task.objects.filter(project_id=project_id)

    def get_project(self):
        if not hasattr(self, '_project'):
            accessible_projects = Project.objects.filter(
                Q(owner=self.request.user) |
                Q(members=self.request.user)
            ).distinct()

            self._project = get_object_or_404(
                accessible_projects,
                pk=self.kwargs['project_id']
            )

        return self._project

    def perform_create(self, serializer):
        serializer.save(project=self.get_project())

class TaskDetailView(generics.RetrieveUpdateDestroyAPIView):
    serializer_class = TaskSerializer
    permission_classes = [
        permissions.IsAuthenticated,
        IsTaskAssigneeOrOwner
    ]

    def get_queryset(self):
        user = self.request.user

        return Task.objects.filter(
            Q(project__owner=user) |
            Q(project__members=user) |
            Q(assigned_users=user)
        ).distinct()