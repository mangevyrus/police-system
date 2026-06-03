from rest_framework import viewsets

from .models import AuditLog
from .serializers import AuditLogSerializer

from core.permissions import (
    IsSupervisorOrAdmin
)


class AuditLogViewSet(
    viewsets.ReadOnlyModelViewSet
):

    serializer_class = (
        AuditLogSerializer
    )

    permission_classes = [
        IsSupervisorOrAdmin
    ]

    queryset = (
        AuditLog.objects
        .all()
        .order_by('-timestamp')
    )