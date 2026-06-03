from rest_framework.views import APIView
from rest_framework.response import Response
from rest_framework.permissions import IsAuthenticated

from cases.models import Case
from evidence.models import Evidence
from custody.models import CustodyLog
from accounts.models import User


class DashboardStatsView(APIView):

    permission_classes = [
        IsAuthenticated
    ]

    def get(self, request):

        data = {

            "total_cases":
            Case.objects.count(),

            "open_cases":
            Case.objects.filter(
                status='OPEN'
            ).count(),

            "closed_cases":
            Case.objects.filter(
                status='CLOSED'
            ).count(),

            "under_investigation":
            Case.objects.filter(
                status='UNDER_INVESTIGATION'
            ).count(),

            "total_evidence":
            Evidence.objects.count(),

            "custody_transfers":
            CustodyLog.objects.count(),

            "total_users":
            User.objects.count()
        }

        return Response(data)