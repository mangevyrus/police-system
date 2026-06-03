from rest_framework import viewsets
from rest_framework.permissions import IsAuthenticated

from .models import Case
from .serializers import CaseSerializer

from audit.utils import create_audit_log
from core.permissions import (
    IsInvestigatorOrAdmin
)

class CaseViewSet(viewsets.ModelViewSet):

    serializer_class = CaseSerializer

    permission_classes = [
    IsInvestigatorOrAdmin
]

    def get_queryset(self):

        queryset = Case.objects.all()

        search = self.request.query_params.get(
            'search'
        )

        if search:
            queryset = queryset.filter(
                title__icontains=search
            )

        return queryset

    def perform_create(self, serializer):

       case = serializer.save(
        created_by=self.request.user
    )

       create_audit_log(
        self.request.user,
        "Created Case",
        "CASES",
        f"Case Number: {case.case_number}"
    )