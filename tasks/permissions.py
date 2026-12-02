
from rest_framework import permissions


class IsTaskAssigneeOrOwner(permissions.BasePermission):
    """
    Project owners and members can read tasks.
    Project owners and task assignees can update or delete tasks.
    """

    def has_object_permission(self, request, view, obj):
        user = request.user

        is_owner = user == obj.project.owner

        is_member = obj.project.members.filter(
            pk=user.pk
        ).exists()

        is_assignee = obj.is_assigned_to(user)

        if request.method in permissions.SAFE_METHODS:
            return is_owner or is_member or is_assignee

        return is_owner or is_assignee
