from rest_framework import permissions

class IsTaskAssigneeOrOwner(permissions.BasePermission):
    """
    Custom permission to allow only the assignee or project owner to edit/delete a task.
    """
    def has_object_permission(self, request, view, obj):
        # Read permission is allowed for anyone
        if request.method in permissions.SAFE_METHODS:
            return True
        # Write permissions are only allowed to the assignee or project owner
        return request.user == obj.assigned_users or request.user == obj.project.owner
