from rest_framework import viewsets
from rest_framework.permissions import IsAuthenticated
from audit.utils import create_audit_log
from .models import Evidence
from .serializers import EvidenceSerializer
from core.permissions import (
    IsEvidenceOfficerOrAdmin
)

class EvidenceViewSet(viewsets.ModelViewSet):

    queryset = Evidence.objects.all()

    serializer_class = EvidenceSerializer

    permission_classes = [
    IsEvidenceOfficerOrAdmin
]
    
    # evidence/views.py

def get_queryset(self):

    queryset = Evidence.objects.all()

    case_id = self.request.query_params.get('case')

    if case_id:
        queryset = queryset.filter(case_id=case_id)

    return queryset

def perform_create(self, serializer):

    evidence = serializer.save()

    create_audit_log(
        self.request.user,
        "Registered Evidence",
        "EVIDENCE",
        evidence.evidence_number
    )