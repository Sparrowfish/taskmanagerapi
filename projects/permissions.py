from rest_framework import permissions

class IsOwnerOrMemberReadOnly(permissions.BasePermission):
    """
    - Members can read.
    - Owner can edit/delete.
    - Others have no access.
    """
    def has_object_permission(self, request, view, obj):
        # Safe methods: GET, HEAD, OPTIONS
        if request.method in permissions.SAFE_METHODS:
            return request.user in obj.members.all() or request.user == obj.owner

        # Write permissions: only owner can modify
        return request.user == obj.owner
