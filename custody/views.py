from rest_framework import viewsets

from .models import CustodyLog
from .serializers import CustodyLogSerializer

from audit.utils import create_audit_log
from core.permissions import (
    IsEvidenceOfficerOrAdmin
)


class CustodyLogViewSet(viewsets.ModelViewSet):

    serializer_class = CustodyLogSerializer

    permission_classes = [
        IsEvidenceOfficerOrAdmin
    ]

    queryset = CustodyLog.objects.all().order_by(
        '-action_date'
    )

    def get_queryset(self):

        queryset = CustodyLog.objects.all()

        evidence_id = self.request.query_params.get(
            'evidence'
        )

        if evidence_id:

            queryset = queryset.filter(
                evidence_id=evidence_id
            )

        return queryset.order_by(
            '-action_date'
        )

    def perform_create(self, serializer):

        log = serializer.save(
            performed_by=self.request.user
        )

        create_audit_log(
            self.request.user,
            "Custody Transfer",
            "CUSTODY",
            log.evidence.evidence_number
        )