from rest_framework import permissions


class IsReviewer(permissions.BasePermission):
    """Grants access if user is object's reviewer."""

    def has_object_permission(self, request, view, obj):
        """True if user is object's reviewer, otherwise false."""
        return request.user == obj.reviewer
