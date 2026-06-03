from rest_framework import viewsets

from .models import User

from .serializers import (
    UserManagementSerializer
)

from core.permissions import (
    IsAdmin
)


class UserManagementViewSet(
    viewsets.ModelViewSet
):

    queryset = User.objects.all()

    serializer_class = (
        UserManagementSerializer
    )

    permission_classes = [
        IsAdmin
    ]

    def get_queryset(self):

        queryset = User.objects.all()

        search = self.request.query_params.get(
            "search"
        )

        if search:

            queryset = queryset.filter(
                username__icontains=search
            )

        return queryset