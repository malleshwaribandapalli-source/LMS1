
from rest_framework.permissions import BasePermission, SAFE_METHODS


class IsAdminOrTeacherOrReadOnly(BasePermission):

    """
    ADMIN and TEACHER can create, update and delete.
    STUDENT can only view.
    """

    def has_permission(self, request, view):

        user = request.user

        if not user or not user.is_authenticated:
            return False

        # Allow all authenticated users to read
        if request.method in SAFE_METHODS:
            return True

        # Allow only ADMIN and TEACHER to modify
        return getattr(user, 'role', None) in ['ADMIN', 'TEACHER']
    