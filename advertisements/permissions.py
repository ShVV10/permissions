from rest_framework.permissions import BasePermission

class IsOwnerOrReadOnly(BasePermission):
    def has_object_permission(self, request, view, obj):
        if request.method in ['CREATE', 'PUT', 'PATCH', 'DELETE']:
            return obj.creator == request.user
        return True