from rest_framework.permissions import BasePermission

class IsManager(BasePermission):
    """
    Allows access only to users who have an EmployeeProfile with is_manager=True.
    Falls back to is_staff if no profile exists.
    """
    def has_permission(self, request, view):
        u = request.user
        if not u or not u.is_authenticated:
            return False
        prof = getattr(u, "employee_profile", None)
        return (getattr(prof, "is_manager", False)) or u.is_staff


class IsOwnerOrManager(BasePermission):
    """
    Object-level: allow the owner of the leave OR any manager.
    """
    def has_object_permission(self, request, view, obj):
        if IsManager().has_permission(request, view):
            return True
        return obj.employee_id == request.user.id
