from rest_framework import permissions


class IsAdminUser(permissions.BasePermission):
    """
    Permiso que solo permite acceso a usuarios administradores (staff)
    """
    message = 'Solo los administradores pueden realizar esta acción.'
    
    def has_permission(self, request, view):
        return request.user and request.user.is_authenticated and request.user.is_staff


class IsAdminOrReadOnly(permissions.BasePermission):
    """
    Permiso que permite lectura a todos, pero escritura solo a admins
    """
    def has_permission(self, request, view):
        # Permitir métodos de lectura (GET, HEAD, OPTIONS) a todos
        if request.method in permissions.SAFE_METHODS:
            return True
        
        # Permitir escritura solo a admins autenticados
        return request.user and request.user.is_authenticated and request.user.is_staff


class IsOwnerOrAdmin(permissions.BasePermission):
    """
    Permiso que permite acceso al propietario del objeto o a admins
    """
    message = 'Solo el propietario o un administrador puede realizar esta acción.'
    
    def has_object_permission(self, request, view, obj):
        # Admins tienen acceso completo
        if request.user and request.user.is_staff:
            return True
        
        # El propietario tiene acceso
        if hasattr(obj, 'user'):
            return obj.user == request.user
        
        return False


class IsAuthenticatedOrReadOnly(permissions.BasePermission):
    """
    Permiso que permite lectura a todos, pero escritura solo a usuarios autenticados
    """
    def has_permission(self, request, view):
        # Permitir métodos de lectura a todos
        if request.method in permissions.SAFE_METHODS:
            return True
        
        # Permitir escritura solo a usuarios autenticados
        return request.user and request.user.is_authenticated


class IsOwner(permissions.BasePermission):
    """
    Permiso que solo permite acceso al propietario del objeto
    """
    message = 'Solo el propietario puede realizar esta acción.'
    
    def has_object_permission(self, request, view, obj):
        if hasattr(obj, 'user'):
            return obj.user == request.user
        return False


class IsSuperUser(permissions.BasePermission):
    """
    Permiso que solo permite acceso a superusuarios
    """
    message = 'Solo los superusuarios pueden realizar esta acción.'
    
    def has_permission(self, request, view):
        return request.user and request.user.is_authenticated and request.user.is_superuser
