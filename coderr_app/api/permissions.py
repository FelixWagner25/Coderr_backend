from rest_framework import permissions


class IsOrderBusinessUser(permissions.BasePermission):
    """Grants access to order object if user has type business user."""

    def has_object_permission(self, request, view, obj):
        """True if user has type business user, otherwise false."""
        return request.user == obj.business_user


class IsReviewer(permissions.BasePermission):
    """Grants access if user is object's reviewer."""

    def has_object_permission(self, request, view, obj):
        """True if user is object's reviewer, otherwise false."""
        return request.user == obj.reviewer
