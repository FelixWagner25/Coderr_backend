from rest_framework import permissions


class IsObjectCreator(permissions.BasePermission):
    """Grants access if user is object's creator."""

    def has_object_permission(self, request, view, obj):
        """True if user is object's user, otherwise false."""
        return request.user == obj.user
