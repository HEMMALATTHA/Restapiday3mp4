from django.shortcuts import render

# Create your views here.
from rest_framework import viewsets, status
from rest_framework.decorators import action
from rest_framework.response import Response
from rest_framework.permissions import IsAuthenticated
from .models import LeaveRequest
from .serializers import LeaveRequestSerializer
from .permissions import IsManager, IsOwnerOrManager

class LeaveRequestViewSet(viewsets.ModelViewSet):
    """
    - Employees create/list their own leaves.
    - Managers can see all leaves and approve/reject.
    - Auth: BasicAuth or TokenAuth (configured in settings).
    """
    serializer_class = LeaveRequestSerializer
    permission_classes = [IsAuthenticated, IsOwnerOrManager]

    def get_queryset(self):
        user = self.request.user
        # Managers see everything; employees only their own
        if IsManager().has_permission(self.request, self):
            return LeaveRequest.objects.all()
        return LeaveRequest.objects.filter(employee=user)

    def get_permissions(self):
        # For approve/reject, require manager
        if self.action in ["approve", "reject"]:
            return [IsAuthenticated(), IsManager()]
        return super().get_permissions()

    def get_serializer_context(self):
        ctx = super().get_serializer_context()
        ctx["request"] = self.request
        return ctx

    @action(detail=True, methods=["post"])
    def approve(self, request, pk=None):
        leave = self.get_object()
        leave.status = LeaveRequest.Status.APPROVED
        leave.save(update_fields=["status"])
        return Response({"id": leave.id, "status": leave.status}, status=status.HTTP_200_OK)

    @action(detail=True, methods=["post"])
    def reject(self, request, pk=None):
        leave = self.get_object()
        leave.status = LeaveRequest.Status.REJECTED
        leave.save(update_fields=["status"])
        return Response({"id": leave.id, "status": leave.status}, status=status.HTTP_200_OK)
