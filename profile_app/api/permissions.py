from rest_framework import permissions


class IsProfileOwner(permissions.BasePermission):
    """Grants access if user is user profile owner."""

    def has_object_permission(self, request, view, obj):
        """True if user is equal to user object, otherwise false."""
        return request.user == obj
