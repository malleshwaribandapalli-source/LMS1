from rest_framework.permissions import BasePermission, SAFE_METHODS


class IsAdminOrTeacherOrReadOnly(BasePermission):

    def has_permission(self, request, view):

        if request.method in SAFE_METHODS:
            return request.user.is_authenticated

        if request.user.is_authenticated:
            return request.user.role in ['ADMIN', 'TEACHER']

        return False