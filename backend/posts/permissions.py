from rest_framework import permissions

class IsAuthorOrReadOnly(permissions.BasePermission):
    def has_object_permission(self, request, view, obj):
        # GET запити дозволені всім авторизованим
        if request.method in permissions.SAFE_METHODS:
            return True
        # PUT, DELETE — тільки автору
        return obj.author == request.user