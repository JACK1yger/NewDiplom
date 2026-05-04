from rest_framework.permissions import BasePermission
from .models import RolePermission

class HasPermission(BasePermission):
    def has_permission(self, request, view):
        user = request.user

        if not user.is_authenticated:
            return False

        if not hasattr(user, 'userprofile'):
            return False

        role = user.userprofile.role
        permissions = RolePermission.objects.filter(role=role)

        codes = [p.permission.code for p in permissions]

        print("USER:", user)
        print("ROLE:", role)
        print("CODES:", codes)
        print("METHOD:", request.method)

        if request.method == 'GET':
            return 'view_content' in codes
        elif request.method == 'POST':
            return 'create_content' in codes
        elif request.method in ['PUT', 'PATCH']:
            return 'edit_content' in codes
        elif request.method == 'DELETE':
            return 'delete_content' in codes

        return False